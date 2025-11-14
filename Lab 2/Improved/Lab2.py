from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import logging

class CustomerTier(Enum):
    BASIC = "basic"
    PREMIUM = "premium"
    VIP = "vip"

class DiscountType(Enum):
    PERCENTAGE = "percentage"
    FIXED_AMOUNT = "fixed"
    BUY_X_GET_Y = "bogo"

@dataclass
class Item:
    id: str
    name: str
    price: Decimal
    category: str
    tax_exempt: bool = False

@dataclass
class CartItem:
    item: Item
    quantity: int

@dataclass
class DiscountRule:
    code: str
    discount_type: DiscountType
    value: Decimal
    min_order_amount: Decimal = Decimal('0')
    max_uses_per_customer: int = None
    valid_categories: List[str] = None

class PricingEngine:
    def __init__(self):
        self.tax_rates: Dict[str, Decimal] = {
            'US': Decimal('0.08'),
            'CA': Decimal('0.12'),
            'UK': Decimal('0.20')
        }
        
        self.tier_discounts: Dict[CustomerTier, Decimal] = {
            CustomerTier.BASIC: Decimal('0'),
            CustomerTier.PREMIUM: Decimal('0.05'),
            CustomerTier.VIP: Decimal('0.10')
        }
        
        self.discount_rules: Dict[str, DiscountRule] = {
            'SAVE10': DiscountRule('SAVE10', DiscountType.PERCENTAGE, Decimal('0.10')),
            'WELCOME': DiscountRule('WELCOME', DiscountType.PERCENTAGE, Decimal('0.15'), Decimal('50')),
            'NEWUSER': DiscountRule('NEWUSER', DiscountType.FIXED_AMOUNT, Decimal('20'), Decimal('100'))
        }
        
    def calculate_item_price(self, item: Item, quantity: int, customer_tier: CustomerTier) -> Decimal:
        """Calculate price for a single item with quantity and tier discount"""
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if item.price < 0:
            raise ValueError("Item price cannot be negative")
            
        base_price = item.price * Decimal(str(quantity))
        tier_discount = self.tier_discounts.get(customer_tier, Decimal('0'))
        discounted_price = base_price * (Decimal('1') - tier_discount)
        
        return discounted_price.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
    def apply_discounts(self, cart: List[CartItem], promotional_codes: List[str], 
                       customer_tier: CustomerTier) -> Dict[str, Decimal]:
        """Apply discounts and return detailed breakdown"""
        if not cart:
            raise ValueError("Cart cannot be empty")
            
        subtotal = Decimal('0')
        for cart_item in cart:
            item_total = self.calculate_item_price(cart_item.item, cart_item.quantity, customer_tier)
            subtotal += item_total
            
        discount_amount = Decimal('0')
        applied_codes = []
        
        for code in promotional_codes:
            if code not in self.discount_rules:
                logging.warning(f"Invalid promotional code: {code}")
                continue
                
            rule = self.discount_rules[code]
            
            # Check minimum order amount
            if subtotal < rule.min_order_amount:
                logging.info(f"Code {code} requires minimum order of {rule.min_order_amount}")
                continue
                
            # Apply discount based on type
            if rule.discount_type == DiscountType.PERCENTAGE:
                code_discount = subtotal * rule.value
            elif rule.discount_type == DiscountType.FIXED_AMOUNT:
                code_discount = min(rule.value, subtotal)  # Don't exceed subtotal
            else:
                code_discount = Decimal('0')  # BOGO logic would go here
                
            discount_amount += code_discount
            applied_codes.append(code)
            
        final_total = max(Decimal('0'), subtotal - discount_amount)
        
        return {
            'subtotal': subtotal,
            'discount_amount': discount_amount,
            'final_total': final_total,
            'applied_codes': applied_codes
        }
        
    def calculate_tax(self, subtotal: Decimal, location: str, cart: List[CartItem]) -> Decimal:
        """Calculate tax with exemption handling"""
        if location not in self.tax_rates:
            raise ValueError(f"Tax rate not available for location: {location}")
            
        tax_rate = self.tax_rates[location]
        taxable_amount = Decimal('0')
        
        for cart_item in cart:
            if not cart_item.item.tax_exempt:
                item_total = cart_item.item.price * Decimal(str(cart_item.quantity))
                taxable_amount += item_total
                
        tax_amount = taxable_amount * tax_rate
        return tax_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)