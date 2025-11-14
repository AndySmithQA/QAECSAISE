import pytest
from decimal import Decimal
from Lab2 import PricingEngine, Item, CartItem, CustomerTier

class TestPricingEngine:
    
    @pytest.fixture
    def engine(self):
        return PricingEngine()
        
    @pytest.fixture
    def sample_item(self):
        return Item('1', 'Test Product', Decimal('100.00'), 'electronics')
        
    def test_calculate_item_price_basic_tier(self, engine, sample_item):
        result = engine.calculate_item_price(sample_item, 2, CustomerTier.BASIC)
        assert result == Decimal('200.00')
        
    def test_calculate_item_price_premium_tier(self, engine, sample_item):
        result = engine.calculate_item_price(sample_item, 2, CustomerTier.PREMIUM)
        assert result == Decimal('190.00')  # 5% discount
        
    def test_calculate_item_price_invalid_quantity(self, engine, sample_item):
        with pytest.raises(ValueError, match="Quantity must be positive"):
            engine.calculate_item_price(sample_item, 0, CustomerTier.BASIC)
            
    def test_calculate_item_price_negative_quantity(self, engine, sample_item):
        with pytest.raises(ValueError, match="Quantity must be positive"):
            engine.calculate_item_price(sample_item, -1, CustomerTier.BASIC)
            
    def test_apply_discounts_valid_code(self, engine, sample_item):
        cart = [CartItem(sample_item, 1)]
        result = engine.apply_discounts(cart, ['SAVE10'], CustomerTier.BASIC)
        
        assert result['subtotal'] == Decimal('100.00')
        assert result['discount_amount'] == Decimal('10.00')
        assert result['final_total'] == Decimal('90.00')
        assert 'SAVE10' in result['applied_codes']
        
    def test_apply_discounts_minimum_order_not_met(self, engine, sample_item):
        """WELCOME code requires $50 minimum"""
        low_price_item = Item('2', 'Cheap Item', Decimal('30.00'), 'misc')
        cart = [CartItem(low_price_item, 1)]
        result = engine.apply_discounts(cart, ['WELCOME'], CustomerTier.BASIC)
        
        assert result['discount_amount'] == Decimal('0.00')
        assert len(result['applied_codes']) == 0
        
    def test_apply_discounts_invalid_code(self, engine, sample_item):
        cart = [CartItem(sample_item, 1)]
        result = engine.apply_discounts(cart, ['INVALID'], CustomerTier.BASIC)
        
        assert result['discount_amount'] == Decimal('0.00')
        assert len(result['applied_codes']) == 0
        
    def test_apply_discounts_multiple_codes(self, engine):
        expensive_item = Item('3', 'Expensive Item', Decimal('200.00'), 'luxury')
        cart = [CartItem(expensive_item, 1)]
        result = engine.apply_discounts(cart, ['SAVE10', 'NEWUSER'], CustomerTier.BASIC)
        
        # Should apply both 10% discount and $20 fixed discount
        expected_discount = Decimal('200.00') * Decimal('0.10') + Decimal('20.00')
        assert result['discount_amount'] == expected_discount
        
    def test_apply_discounts_empty_cart(self, engine):
        with pytest.raises(ValueError, match="Cart cannot be empty"):
            engine.apply_discounts([], ['SAVE10'], CustomerTier.BASIC)
            
    def test_calculate_tax_standard_rate(self, engine, sample_item):
        cart = [CartItem(sample_item, 1)]
        tax = engine.calculate_tax(Decimal('100.00'), 'US', cart)
        assert tax == Decimal('8.00')  # 8% of $100
        
    def test_calculate_tax_with_exempt_items(self, engine):
        taxable_item = Item('1', 'Taxable', Decimal('100.00'), 'electronics')
        exempt_item = Item('2', 'Exempt', Decimal('50.00'), 'medicine', tax_exempt=True)
        cart = [CartItem(taxable_item, 1), CartItem(exempt_item, 1)]
        
        tax = engine.calculate_tax(Decimal('150.00'), 'US', cart)  
        assert tax == Decimal('8.00')  # Only $100 is taxable
        
    def test_calculate_tax_invalid_location(self, engine, sample_item):
        cart = [CartItem(sample_item, 1)]
        with pytest.raises(ValueError, match="Tax rate not available"):
            engine.calculate_tax(Decimal('100.00'), 'INVALID', cart)
            
    def test_pricing_precision(self, engine):
        """Test that decimal precision is maintained"""
        item = Item('1', 'Precision Test', Decimal('33.33'), 'test')
        result = engine.calculate_item_price(item, 3, CustomerTier.PREMIUM)
        # 33.33 * 3 * 0.95 = 94.9935, should round to 94.99
        assert result == Decimal('94.99')
        
    def test_discount_cannot_exceed_subtotal(self, engine):
        """Test that fixed discounts don't make total negative"""
        cheap_item = Item('1', 'Cheap', Decimal('10.00'), 'test')
        cart = [CartItem(cheap_item, 1)]
        result = engine.apply_discounts(cart, ['NEWUSER'], CustomerTier.BASIC)  # $20 off
        
        assert result['final_total'] == Decimal('0.00')  # Not negative
        assert result['discount_amount'] == Decimal('10.00')  # Limited to subtotal