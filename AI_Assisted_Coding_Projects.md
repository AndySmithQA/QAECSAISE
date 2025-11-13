# Ensuring Code Quality and Security in AI Assisted Software Development
## Challenging Lab Projects for 1-Day ILT Course

**Length**: 1 day  
**Format**: Instructor-Led Training (ILT)  
**Part of**: AI in Software Development Pathway

---

## Course Structure & Objectives

### Learning Objectives
- Use AI tools effectively while maintaining ownership of code quality and security
- Identify and fix common quality and security issues in AI-generated code  
- Apply testing, static analysis, and policy enforcement to AI-assisted workflows
- Make informed decisions about when and how to trust AI-generated code

---

## Module 1: Kick off & AI Landscape (9:30 - 11:00)
**Focus**: AI capabilities, benefits vs pitfalls, prompting techniques

### Lab 1: Evaluating AI Generated Code Quality
**Goal**: Learn to critically review AI output

**Challenge Project**: **Task Management API with Complex Business Logic**

**Scenario**: You're building a project management system where tasks have dependencies, priority levels, and resource allocation constraints.

**AI Prompting Task**: 
Use AI to generate a function that:
- Creates a new task with dependencies
- Validates task scheduling conflicts  
- Calculates critical path for project completion
- Handles resource over-allocation scenarios

**Specific Requirements**:
```
Create a TaskManager class that can:
1. Add tasks with dependencies (prerequisite tasks)
2. Detect circular dependencies 
3. Calculate earliest start dates
4. Assign resources without conflicts
5. Generate project timeline with critical path
```

**Quality Review Process**:
1. Generate the code using AI (Copilot, ChatGPT, etc.)
2. Apply the **Code Review Checklist** (Appendix 1) systematically
3. Identify specific issues in each category:
   - **Correctness**: Does it handle circular dependencies?
   - **Edge Cases**: What if task has no dependencies? Empty resource pool?
   - **Assumptions**: Does AI assume specific data structures?
   - **Complexity**: Is the algorithm overly complex for the problem?

**Expected Discoveries**:
- Missing input validation
- Unhandled edge cases (circular dependencies)
- Inefficient algorithms (O(n²) where O(n) possible)
- Hard-coded assumptions about data formats
- Missing error handling for invalid states

**Deliverable**: Annotated code with quality issues identified and prioritized

---

## Module 2: Understanding AI Quality Pitfalls (11:15 - 12:30)
**Focus**: Common failure patterns, consistency, automated reviews

### Lab 2: Testing and Refactoring AI Code
**Goal**: Reinforce AI output with human-driven validation

**Challenge Project**: **E-commerce Price Calculator with Dynamic Discounts**

**Scenario**: Building on Lab 1's complexity, create a pricing engine that handles multiple discount types, tax calculations, and promotional rules.

**AI Generation Phase**:
Prompt AI to create:
```
PricingEngine class with methods:
1. calculateItemPrice(item, quantity, customerTier)  
2. applyDiscounts(cart, promotionalCodes)
3. calculateTax(subtotal, location, itemCategories)
4. processBulkDiscount(items, quantity)
5. validatePromotionalCode(code, customerHistory)
```

**Human Testing & Validation Phase**:
1. **Generate AI Test Cases**: Ask AI to create unit tests for the pricing engine
2. **Run Tests**: Execute the AI-generated tests and observe results
3. **Identify Gaps**: Look for missing test scenarios:
   - Negative quantities or prices
   - Invalid promotional codes
   - Tax calculation edge cases (tax-exempt items)
   - Discount stacking scenarios
   - Currency precision issues
   - Concurrent discount applications

**Common AI Testing Pitfalls to Discover**:
- **Happy Path Bias**: AI often generates only success scenarios
- **Assumption Leakage**: Tests may assume specific business rules not explicitly stated
- **Missing Boundary Tests**: Edge cases around min/max values
- **Incomplete Error Scenarios**: Exception handling not properly tested
- **Static Test Data**: Hard-coded values instead of parametrized tests

**Refactoring Exercise**:
1. Identify code smells in AI-generated implementation
2. Refactor for better separation of concerns
3. Add missing error handling
4. Implement proper logging without exposing sensitive data
5. Add performance optimizations

**Success Metrics**:
- Test coverage >90% with meaningful tests
- All edge cases identified and handled
- Performance benchmarks met
- Code passes static analysis tools

**Deliverable**: Refactored code with comprehensive test suite and documentation of changes made

---

## Module 3: Security in AI Assisted Development (13:30 - 15:00)
**Focus**: OWASP Top 10, security scanning, vulnerability detection

### Lab 3: Spot and Fix Vulnerabilities
**Goal**: Strengthen security awareness in AI-generated code

**Challenge Project**: **User Registration & Authentication System**

**Scenario**: Create a user management system with registration, login, password reset, and profile management - a system where security vulnerabilities commonly occur.

**Phase 1: AI Code Generation**
Prompt AI to create:
```
UserManagementSystem with:
1. registerUser(email, password, personalInfo)
2. authenticateUser(email, password) 
3. resetPassword(email, newPassword, resetToken)
4. updateProfile(userId, profileData)
5. deleteUser(userId, confirmPassword)
6. getUserData(userId, requestingUserId)
```

**Phase 2: Deliberate Vulnerability Introduction**
The instructor will provide **pre-seeded vulnerable code snippets** that demonstrate common OWASP Top 10 issues:

1. **A01 - Broken Access Control**
   ```python
   def getUserData(userId, requestingUserId):
       # Vulnerable: No authorization check
       return database.query(f"SELECT * FROM users WHERE id = {userId}")
   ```

2. **A02 - Cryptographic Failures**
   ```python  
   def hashPassword(password):
       # Vulnerable: Weak hashing, no salt
       return hashlib.md5(password.encode()).hexdigest()
   ```

3. **A03 - Injection**
   ```python
   def findUserByEmail(email):
       # Vulnerable: SQL injection
       query = f"SELECT * FROM users WHERE email = '{email}'"
       return database.execute(query)
   ```

4. **A07 - Identification and Authentication Failures**
   ```python
   def resetPassword(email, newPassword, resetToken):
       # Vulnerable: No token validation, weak session management
       user = findUserByEmail(email)
       user.password = hashPassword(newPassword)
       return "Password reset successful"
   ```

**Phase 3: Security Analysis Exercise**
1. **Manual Code Review**: Use security-focused checklist to identify vulnerabilities
2. **Tool-Assisted Analysis**: Run SonarQube, Bandit, or similar security scanners
3. **Compare Results**: Manual detection vs automated tool detection

**Phase 4: Secure Implementation**
Fix identified vulnerabilities with proper implementations:
- Parameterized queries for injection prevention
- Strong password hashing (bcrypt/Argon2)
- Proper authorization checks
- Secure token generation and validation
- Input validation and sanitization
- Rate limiting for authentication attempts

**Phase 5: Security Testing**
Create test cases that attempt to exploit the original vulnerabilities:
- SQL injection payloads
- Authorization bypass attempts  
- Brute force attack simulations
- Token manipulation tests

**Advanced Challenge**: **Multi-Factor Authentication**
Extend the system with MFA using TOTP:
- Generate secure backup codes
- Handle authentication flow edge cases
- Prevent timing attacks during verification
- Secure QR code generation for app setup

**Success Criteria**:
- All OWASP Top 10 vulnerabilities identified and fixed
- Security tools show zero critical/high issues
- Penetration testing scenarios pass
- Performance remains acceptable with security measures

**Deliverable**: Secure authentication system with security test suite and vulnerability assessment report

---

## Module 4: Governance, IP and Compliance (15:15 - 16:30)
**Focus**: Code provenance, licensing, data protection, AI policies

### Group Activity: Create a "Responsible AI Coding Policy"

**Challenge Project**: **Organizational AI Governance Framework**

**Scenario**: Your organization is adopting AI-assisted development tools across multiple teams. You need to create comprehensive policies that balance productivity gains with risk management.

**Group Exercise Structure** (Teams of 4-5):

**Phase 1: Risk Assessment Workshop (20 minutes)**
Each team analyzes a different scenario:

- **Team A**: **Financial Services Scenario**
  - Building banking applications with PCI DSS compliance
  - Handling customer financial data
  - Regulatory audit requirements
  
- **Team B**: **Healthcare Technology Scenario**  
  - HIPAA compliance requirements
  - Patient data protection
  - Medical device software regulations
  
- **Team C**: **Government/Defense Scenario**
  - Security clearance requirements
  - Data sovereignty concerns
  - Supply chain security

- **Team D**: **E-commerce/Retail Scenario**
  - GDPR/CCPA compliance
  - Payment processing
  - Customer data privacy

**Phase 2: Policy Development (30 minutes)**
Each team creates policies addressing:

1. **AI Tool Selection & Approval**
   - Approved AI tools list
   - Evaluation criteria for new tools
   - Data handling and privacy policies
   - Vendor security assessments

2. **Code Provenance & IP Protection**
   - Attribution requirements for AI-generated code
   - License compliance checking procedures
   - Intellectual property risk assessment
   - Code similarity detection processes

3. **Quality & Security Gates**
   - Mandatory review processes for AI-generated code
   - Automated scanning requirements
   - Human oversight checkpoints
   - Security testing standards

4. **Training & Competency Requirements**
   - Developer AI literacy standards
   - Security awareness training
   - Code review competencies
   - Ongoing education requirements

5. **Incident Response & Audit**
   - AI-related security incident procedures
   - Audit trail requirements
   - Compliance reporting processes
   - Breach notification protocols

**Phase 3: Policy Presentation & Critique (25 minutes)**
- Each team presents their 5-minute policy summary
- Other teams provide feedback on gaps and improvements
- Instructor facilitates discussion on implementation challenges

**Phase 4: Synthesis & Action Planning (15 minutes)**
- Combine best practices from all teams
- Identify common challenges across industries
- Create implementation roadmap
- Define success metrics for policy adoption

**Advanced Discussion Points**:
- **AI Model Transparency**: How to handle "black box" AI recommendations
- **Liability & Responsibility**: Who is responsible when AI code causes issues?
- **Continuous Monitoring**: How to detect policy violations in real-time
- **Change Management**: How to keep policies current with evolving AI capabilities

**Challenge Questions for Teams**:
1. How do you balance developer productivity with security requirements?
2. What happens when AI generates code that violates licensing terms?
3. How do you ensure consistent policy enforcement across global teams?
4. What metrics indicate your AI governance is working effectively?
5. How do you handle AI-generated code in legacy systems?

**Deliverable**: 
- **Responsible AI Coding Policy Document** (2-3 pages)
- **Implementation Checklist** with timeline
- **Risk Mitigation Strategies** specific to industry context
- **Measurement Framework** for policy effectiveness

---

## Course Wrap-up and Key Takeaways (16:15 - 16:30)

### Critical Success Factors
1. **Human Oversight Remains Essential**: AI accelerates development but cannot replace human judgment
2. **Security-First Mindset**: Every AI-generated line needs security consideration
3. **Quality Gates Are Non-Negotiable**: Automated testing and review processes are crucial
4. **Continuous Learning**: AI capabilities evolve rapidly; policies must adapt
5. **Team Collaboration**: Effective AI adoption requires team-wide standards and practices

### Action Items for Participants
- [ ] Implement code review checklist in current projects
- [ ] Set up security scanning in CI/CD pipeline  
- [ ] Create team AI usage guidelines
- [ ] Schedule regular AI tool security reviews
- [ ] Establish AI-generated code attribution practices

### Resources for Further Learning
- OWASP AI Security and Privacy Guide
- NIST AI Risk Management Framework
- Industry-specific AI governance standards
- Vendor security documentation for AI tools

---

## Required Tools & Environment Setup

### AI Development Tools
- **GitHub Copilot** or similar AI coding assistant
- **Rival.ai** - Compare AI Models Side-by-Side tool (for Module 1 demo)
- **ChatGPT/Claude** for code explanation and review
- Web-based AI coding platforms for comparison

### Security & Quality Tools  
- **SonarQube** (for vulnerability scanning demo in Module 3)
- **Bandit** (Python security linting)
- **ESLint Security Plugin** (JavaScript security linting)
- **Snyk** or **Trivy** (dependency vulnerability scanning)
- **OWASP ZAP** (for penetration testing scenarios)

### Development Environment
- **IDE** with AI plugins (VS Code recommended)
- **Git** for version control and code attribution
- **Language environments** (Python 3.8+, Node.js 16+, or Java 11+)
- **Testing frameworks** (pytest, Jest, JUnit as appropriate)
- **Package managers** (pip, npm, Maven as appropriate)

### Optional Advanced Tools
- **GitHub Advanced Security** (for enterprise scenarios)
- **Docker** (for containerized security scanning examples)
- **Semgrep** (for advanced static analysis)

---

## Instructor Notes & Resources

### Pre-Course Preparation
- Set up shared repository with vulnerable code snippets for Module 3
- Prepare SonarQube instance with sample projects
- Create evaluation rubrics for group policy activity
- Set up Rival.ai accounts or demo environment

### Common AI Failure Patterns to Highlight
1. **Hallucinated APIs**: AI inventing non-existent methods or libraries
2. **Security Anti-patterns**: Default to insecure implementations
3. **Missing Edge Cases**: Happy path bias in AI-generated code
4. **Over-engineering**: Unnecessarily complex solutions
5. **Inconsistent Naming**: Mixed conventions within single codebase
6. **Hard-coded Values**: Lack of configuration management
7. **Poor Error Handling**: Generic or missing exception handling

### Assessment Criteria
- **Technical Competency**: Ability to identify and fix AI-generated issues
- **Security Awareness**: Recognition of vulnerability patterns
- **Policy Understanding**: Practical governance framework creation
- **Critical Thinking**: Questioning AI assumptions and outputs
- **Collaborative Skills**: Effective team-based problem solving

---

## Appendix 1: AI-Assisted Code Review Checklist

### Correctness & Functionality
- [ ] Does the code compile/run without errors?
- [ ] Are all requirements or prompt instructions actually implemented?
- [ ] Are inputs validated and edge cases handled?
- [ ] Are assumptions explicit, or is the AI inferring behaviour without clear justification?
- [ ] Does the code produce the expected output in sample test cases?

### Readability & Maintainability  
- [ ] Is the code clear and self-explanatory?
- [ ] Are names (variables, functions, classes) meaningful and consistent?
- [ ] Is there unnecessary complexity or redundant logic (over-engineering)?
- [ ] Are comments concise, accurate, and useful?
- [ ] Does the style match the project's conventions (linting/formatting)?
- [ ] Could another developer easily understand and modify this code later?

### Test Coverage
- [ ] Are there unit or integration tests for key functionality?
- [ ] Do tests check both success and failure paths?
- [ ] Are tests deterministic (no random, flaky behaviour)?
- [ ] Do coverage reports show adequate coverage (>80%)?
- [ ] Is test data realistic and not hard-coded in insecure ways?

### Security
- [ ] Are all inputs validated and sanitized (especially user input)?
- [ ] Does the code avoid insecure functions or libraries?
- [ ] Are secrets, tokens, or credentials handled securely (not hard-coded or logged)?
- [ ] Does it correctly handle authentication and authorization where relevant?
- [ ] Are external calls (APIs, DB queries, file I/O) done safely?
- [ ] Have dependencies been scanned for known vulnerabilities?

### Performance & Efficiency
- [ ] Is the algorithm appropriate for expected data volumes?
- [ ] Are there unnecessary loops, nested calls, or inefficient operations?
- [ ] Are external API or database calls minimized or batched when possible?
- [ ] Is memory or resource management handled properly?

### Reliability & Robustness
- [ ] Does the code gracefully handle exceptions and unexpected states?
- [ ] Are fallback or recovery mechanisms implemented where needed?
- [ ] Are logging and error messages clear and actionable (no sensitive data in logs)?

### Ethical & Legal Considerations
- [ ] Does the code include or reproduce any licensed or copyrighted material?
- [ ] Does it reference or copy large sections from training data examples?
- [ ] Is the AI-generated content clearly attributed or traceable if needed?
- [ ] Does the code comply with organizational or legal AI-use policies?

### Documentation & Context
- [ ] Is there a clear explanation of what the code does and how to use it?
- [ ] Are AI-generated sections labeled or noted in comments/commits?
- [ ] Is rationale provided for non-obvious design choices?
- [ ] Are dependencies and setup steps documented?

---

## Appendix 2: Vulnerable Code Examples for Module 3

### Example 1: SQL Injection Vulnerability
```python
def get_user_orders(user_id, status_filter):
    # VULNERABLE: Direct string interpolation
    query = f"SELECT * FROM orders WHERE user_id = {user_id} AND status = '{status_filter}'"
    return database.execute(query).fetchall()

# Attack vector: status_filter = "'; DROP TABLE orders; --"
```

### Example 2: Weak Authentication  
```javascript
function validateUser(username, password) {
    // VULNERABLE: Weak comparison, timing attack possible
    const user = database.getUser(username);
    if (user && user.password == btoa(password)) {
        return { valid: true, user: user };
    }
    return { valid: false };
}
```

### Example 3: Information Disclosure
```java
public class UserController {
    // VULNERABLE: Exposing internal errors
    @GetMapping("/user/{id}")
    public ResponseEntity<User> getUser(@PathVariable String id) {
        try {
            User user = userService.findById(Long.parseLong(id));
            return ResponseEntity.ok(user);
        } catch (Exception e) {
            // Don't expose stack traces!
            return ResponseEntity.status(500).body(e.getMessage());
        }
    }
}
```

These examples help participants recognize common AI-generated vulnerability patterns and practice secure refactoring techniques.

---

## Appendix 3: Challenge Exemplars & Model Solutions

### Lab 1 Exemplar: Task Management API

#### AI-Generated Code (Typical Output with Issues)
```python
class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.resources = {}
        
    def add_task(self, task_id, name, dependencies, duration, resources_needed):
        # ISSUE: No input validation
        self.tasks[task_id] = {
            'name': name,
            'dependencies': dependencies,
            'duration': duration,
            'resources': resources_needed,
            'start_date': None
        }
        
    def detect_circular_dependencies(self):
        # ISSUE: Inefficient O(n²) algorithm, doesn't handle all cases
        for task_id in self.tasks:
            visited = []
            if self._has_cycle(task_id, visited):
                return True
        return False
        
    def _has_cycle(self, task_id, visited):
        # ISSUE: Incorrect cycle detection logic
        if task_id in visited:
            return True
        visited.append(task_id)
        for dep in self.tasks[task_id]['dependencies']:
            if self._has_cycle(dep, visited):
                return True
        return False
        
    def calculate_earliest_start(self, task_id):
        # ISSUE: No memoization, exponential time complexity
        if not self.tasks[task_id]['dependencies']:
            return 0
        max_end = 0
        for dep in self.tasks[task_id]['dependencies']:
            dep_start = self.calculate_earliest_start(dep)
            dep_end = dep_start + self.tasks[dep]['duration']
            max_end = max(max_end, dep_end)
        return max_end
```

#### Improved Solution with Quality Fixes
```python
from typing import Dict, List, Set, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import logging

@dataclass
class Task:
    task_id: str
    name: str
    dependencies: List[str]
    duration: int
    resources_needed: List[str]
    start_date: Optional[datetime] = None
    earliest_start: Optional[int] = None

class TaskManagerError(Exception):
    """Custom exception for task management errors"""
    pass

class TaskManager:
    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self.resources: Dict[str, int] = {}  # resource_name: available_count
        self._earliest_start_cache: Dict[str, int] = {}
        
    def add_task(self, task_id: str, name: str, dependencies: List[str], 
                 duration: int, resources_needed: List[str]) -> None:
        """Add a task with proper validation"""
        # Input validation
        if not task_id or not isinstance(task_id, str):
            raise TaskManagerError("Task ID must be a non-empty string")
        if task_id in self.tasks:
            raise TaskManagerError(f"Task {task_id} already exists")
        if duration <= 0:
            raise TaskManagerError("Duration must be positive")
        if not name or not isinstance(name, str):
            raise TaskManagerError("Task name must be a non-empty string")
            
        # Validate dependencies exist
        for dep in dependencies:
            if dep not in self.tasks and dep != task_id:
                logging.warning(f"Dependency {dep} for task {task_id} not found")
                
        task = Task(task_id, name, dependencies, duration, resources_needed)
        self.tasks[task_id] = task
        
        # Clear cache when tasks change
        self._earliest_start_cache.clear()
        
        logging.info(f"Added task {task_id} with {len(dependencies)} dependencies")
        
    def detect_circular_dependencies(self) -> bool:
        """Efficient cycle detection using DFS with coloring"""
        WHITE, GRAY, BLACK = 0, 1, 2
        colors = {task_id: WHITE for task_id in self.tasks}
        
        def has_cycle(task_id: str) -> bool:
            if colors[task_id] == GRAY:  # Back edge - cycle detected
                return True
            if colors[task_id] == BLACK:  # Already processed
                return False
                
            colors[task_id] = GRAY
            for dep in self.tasks[task_id].dependencies:
                if dep in self.tasks and has_cycle(dep):
                    return True
            colors[task_id] = BLACK
            return False
            
        for task_id in self.tasks:
            if colors[task_id] == WHITE and has_cycle(task_id):
                return True
        return False
        
    def calculate_earliest_start(self, task_id: str) -> int:
        """Calculate earliest start time with memoization"""
        if task_id not in self.tasks:
            raise TaskManagerError(f"Task {task_id} not found")
            
        if task_id in self._earliest_start_cache:
            return self._earliest_start_cache[task_id]
            
        task = self.tasks[task_id]
        if not task.dependencies:
            self._earliest_start_cache[task_id] = 0
            return 0
            
        max_end = 0
        for dep in task.dependencies:
            if dep in self.tasks:
                dep_start = self.calculate_earliest_start(dep)
                dep_end = dep_start + self.tasks[dep].duration
                max_end = max(max_end, dep_end)
                
        self._earliest_start_cache[task_id] = max_end
        return max_end
        
    def get_critical_path(self) -> List[str]:
        """Find the longest path through the project"""
        if self.detect_circular_dependencies():
            raise TaskManagerError("Cannot calculate critical path: circular dependencies detected")
            
        # Find tasks with no successors (end tasks)
        successors = {task_id: [] for task_id in self.tasks}
        for task_id, task in self.tasks.items():
            for dep in task.dependencies:
                if dep in successors:
                    successors[dep].append(task_id)
                    
        end_tasks = [task_id for task_id, succ in successors.items() if not succ]
        
        if not end_tasks:
            return []
            
        # Find the end task with the latest finish time
        latest_end_task = max(end_tasks, 
                            key=lambda t: self.calculate_earliest_start(t) + self.tasks[t].duration)
        
        # Backtrack to find critical path
        def find_path(task_id: str) -> List[str]:
            task = self.tasks[task_id]
            if not task.dependencies:
                return [task_id]
                
            # Find the dependency that determines our start time
            task_start = self.calculate_earliest_start(task_id)
            critical_dep = None
            for dep in task.dependencies:
                if dep in self.tasks:
                    dep_end = self.calculate_earliest_start(dep) + self.tasks[dep].duration
                    if dep_end == task_start:
                        critical_dep = dep
                        break
                        
            if critical_dep:
                return find_path(critical_dep) + [task_id]
            return [task_id]
            
        return find_path(latest_end_task)
```

### Lab 2 Exemplar: E-commerce Pricing Engine

#### AI-Generated Code (With Testing Gaps)
```python
class PricingEngine:
    def __init__(self):
        self.tax_rates = {'US': 0.08, 'CA': 0.12}
        self.discount_codes = {'SAVE10': 0.10, 'WELCOME': 0.15}
        
    def calculate_item_price(self, item, quantity, customer_tier):
        base_price = item['price'] * quantity
        if customer_tier == 'premium':
            base_price *= 0.95
        return base_price
        
    def apply_discounts(self, cart, promotional_codes):
        total = sum(item['price'] * item['quantity'] for item in cart)
        for code in promotional_codes:
            if code in self.discount_codes:
                total *= (1 - self.discount_codes[code])
        return total
```

#### AI-Generated Tests (Inadequate)
```python
def test_calculate_item_price():
    engine = PricingEngine()
    item = {'price': 100}
    result = engine.calculate_item_price(item, 2, 'premium')
    assert result == 190  # 100 * 2 * 0.95
    
def test_apply_discounts():
    engine = PricingEngine()
    cart = [{'price': 100, 'quantity': 1}]
    result = engine.apply_discounts(cart, ['SAVE10'])
    assert result == 90
```

#### Improved Solution with Comprehensive Testing
```python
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
```

#### Comprehensive Test Suite
```python
import pytest
from decimal import Decimal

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
```

### Lab 3 Exemplar: Secure Authentication System

#### Vulnerable AI-Generated Code
```python
import hashlib
import sqlite3
import jwt
from datetime import datetime

class UserManager:
    def __init__(self):
        self.conn = sqlite3.connect('users.db')
        self.secret_key = "secret123"  # VULNERABLE: Hardcoded secret
        
    def register_user(self, email, password, personal_info):
        # VULNERABLE: No input validation, SQL injection possible
        hashed_password = hashlib.md5(password.encode()).hexdigest()  # VULNERABLE: Weak hashing
        query = f"INSERT INTO users (email, password, info) VALUES ('{email}', '{hashed_password}', '{personal_info}')"
        self.conn.execute(query)
        return "User registered"
        
    def authenticate_user(self, email, password):
        # VULNERABLE: SQL injection, timing attack
        hashed_password = hashlib.md5(password.encode()).hexdigest()
        query = f"SELECT * FROM users WHERE email = '{email}' AND password = '{hashed_password}'"
        result = self.conn.execute(query).fetchone()
        if result:
            token = jwt.encode({'email': email}, self.secret_key)  # VULNERABLE: No expiration
            return {'token': token, 'user': result}
        return None
        
    def reset_password(self, email, new_password, reset_token):
        # VULNERABLE: No token validation
        hashed_password = hashlib.md5(new_password.encode()).hexdigest()
        query = f"UPDATE users SET password = '{hashed_password}' WHERE email = '{email}'"
        self.conn.execute(query)
        return "Password reset"
        
    def get_user_data(self, user_id, requesting_user_id):
        # VULNERABLE: No authorization check
        query = f"SELECT * FROM users WHERE id = {user_id}"
        return self.conn.execute(query).fetchone()
```

#### Secure Implementation
```python
import bcrypt
import secrets
import sqlite3
import jwt
import re
import logging
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from dataclasses import dataclass
from contextlib import contextmanager
import time
import redis

@dataclass
class User:
    id: int
    email: str
    password_hash: str
    created_at: datetime
    last_login: Optional[datetime] = None
    failed_login_attempts: int = 0
    locked_until: Optional[datetime] = None

class SecurityError(Exception):
    """Custom exception for security-related errors"""
    pass

class UserManager:
    def __init__(self, db_path: str, secret_key: str, redis_client: redis.Redis):
        self.db_path = db_path
        self.secret_key = secret_key  # Should be from environment variable
        self.redis_client = redis_client
        self.max_login_attempts = 5
        self.lockout_duration = timedelta(minutes=30)
        self.token_expiry = timedelta(hours=1)
        self.reset_token_expiry = timedelta(minutes=15)
        
        # Initialize database with proper schema
        self._init_database()
        
    def _init_database(self):
        """Initialize database with secure schema"""
        with self._get_db_connection() as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP,
                    failed_login_attempts INTEGER DEFAULT 0,
                    locked_until TIMESTAMP
                )
            ''')
            
            conn.execute('''
                CREATE TABLE IF NOT EXISTS reset_tokens (
                    token TEXT PRIMARY KEY,
                    user_id INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    used BOOLEAN DEFAULT FALSE,
                    FOREIGN KEY (user_id) REFERENCES users (id)
                )
            ''')
            
    @contextmanager
    def _get_db_connection(self):
        """Context manager for database connections"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()
            
    def _validate_email(self, email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
        
    def _validate_password_strength(self, password: str) -> bool:
        """Validate password meets security requirements"""
        if len(password) < 8:
            return False
        if not re.search(r'[A-Z]', password):
            return False
        if not re.search(r'[a-z]', password):
            return False
        if not re.search(r'\d', password):
            return False
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            return False
        return True
        
    def _hash_password(self, password: str) -> str:
        """Securely hash password using bcrypt"""
        salt = bcrypt.gensalt(rounds=12)
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
        
    def _verify_password(self, password: str, password_hash: str) -> bool:
        """Verify password against hash with timing attack protection"""
        try:
            return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
        except Exception:
            # Always take roughly the same time even on error
            bcrypt.checkpw('dummy'.encode('utf-8'), bcrypt.gensalt())
            return False
            
    def _is_user_locked(self, user_row) -> bool:
        """Check if user account is locked"""
        if not user_row['locked_until']:
            return False
        locked_until = datetime.fromisoformat(user_row['locked_until'])
        return datetime.now() < locked_until
        
    def _check_rate_limit(self, identifier: str, max_attempts: int, window_seconds: int) -> bool:
        """Check rate limiting using Redis"""
        key = f"rate_limit:{identifier}"
        current_attempts = self.redis_client.get(key)
        
        if current_attempts is None:
            self.redis_client.setex(key, window_seconds, 1)
            return True
        
        if int(current_attempts) >= max_attempts:
            return False
            
        self.redis_client.incr(key)
        return True
        
    def register_user(self, email: str, password: str, personal_info: Dict[str, Any]) -> Dict[str, Any]:
        """Register a new user with comprehensive validation"""
        # Input validation
        if not email or not isinstance(email, str):
            raise SecurityError("Invalid email")
        if not self._validate_email(email):
            raise SecurityError("Invalid email format")
        if not password or not isinstance(password, str):
            raise SecurityError("Invalid password")
        if not self._validate_password_strength(password):
            raise SecurityError("Password does not meet security requirements")
            
        # Rate limiting for registration
        if not self._check_rate_limit(f"register:{email}", 3, 3600):  # 3 attempts per hour
            raise SecurityError("Too many registration attempts")
            
        email = email.lower().strip()
        password_hash = self._hash_password(password)
        
        try:
            with self._get_db_connection() as conn:
                cursor = conn.execute(
                    "INSERT INTO users (email, password_hash) VALUES (?, ?)",
                    (email, password_hash)
                )
                user_id = cursor.lastrowid
                
            logging.info(f"User registered successfully: {email}")
            return {"user_id": user_id, "email": email, "message": "User registered successfully"}
            
        except sqlite3.IntegrityError:
            raise SecurityError("Email already exists")
            
    def authenticate_user(self, email: str, password: str) -> Optional[Dict[str, Any]]:
        """Authenticate user with security controls"""
        if not email or not password:
            time.sleep(0.5)  # Prevent timing attacks
            return None
            
        # Rate limiting for login attempts
        if not self._check_rate_limit(f"login:{email}", 10, 900):  # 10 attempts per 15 minutes
            raise SecurityError("Too many login attempts")
            
        email = email.lower().strip()
        
        with self._get_db_connection() as conn:
            user_row = conn.execute(
                "SELECT * FROM users WHERE email = ?", (email,)
            ).fetchone()
            
            if not user_row:
                time.sleep(0.5)  # Prevent user enumeration
                return None
                
            # Check if account is locked
            if self._is_user_locked(user_row):
                raise SecurityError("Account is temporarily locked")
                
            # Verify password
            if not self._verify_password(password, user_row['password_hash']):
                # Increment failed attempts
                new_attempts = user_row['failed_login_attempts'] + 1
                locked_until = None
                
                if new_attempts >= self.max_login_attempts:
                    locked_until = datetime.now() + self.lockout_duration
                    
                conn.execute(
                    "UPDATE users SET failed_login_attempts = ?, locked_until = ? WHERE id = ?",
                    (new_attempts, locked_until, user_row['id'])
                )
                
                logging.warning(f"Failed login attempt for {email}. Attempts: {new_attempts}")
                return None
                
            # Successful login - reset failed attempts and update last login
            conn.execute(
                "UPDATE users SET failed_login_attempts = 0, locked_until = NULL, last_login = ? WHERE id = ?",
                (datetime.now(), user_row['id'])
            )
            
        # Generate JWT token
        payload = {
            'user_id': user_row['id'],
            'email': user_row['email'],
            'exp': datetime.utcnow() + self.token_expiry,
            'iat': datetime.utcnow()
        }
        
        token = jwt.encode(payload, self.secret_key, algorithm='HS256')
        
        logging.info(f"Successful login for {email}")
        return {
            'token': token,
            'user': {
                'id': user_row['id'],
                'email': user_row['email'],
                'last_login': user_row['last_login']
            }
        }
        
    def generate_reset_token(self, email: str) -> str:
        """Generate secure password reset token"""
        if not self._validate_email(email):
            raise SecurityError("Invalid email")
            
        # Rate limiting for reset requests
        if not self._check_rate_limit(f"reset:{email}", 3, 3600):  # 3 resets per hour
            raise SecurityError("Too many reset attempts")
            
        email = email.lower().strip()
        
        with self._get_db_connection() as conn:
            user_row = conn.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
            
            if not user_row:
                # Don't reveal if email exists
                logging.warning(f"Password reset requested for non-existent email: {email}")
                return "If the email exists, a reset link has been sent"
                
            # Generate cryptographically secure token
            reset_token = secrets.token_urlsafe(32)
            
            # Store token with expiration
            conn.execute(
                "INSERT INTO reset_tokens (token, user_id) VALUES (?, ?)",
                (reset_token, user_row['id'])
            )
            
        logging.info(f"Password reset token generated for {email}")
        return reset_token
        
    def reset_password(self, reset_token: str, new_password: str) -> Dict[str, str]:
        """Reset password using secure token"""
        if not reset_token or not new_password:
            raise SecurityError("Invalid reset request")
            
        if not self._validate_password_strength(new_password):
            raise SecurityError("Password does not meet security requirements")
            
        with self._get_db_connection() as conn:
            # Validate token
            token_row = conn.execute(
                """SELECT rt.user_id, rt.created_at, rt.used, u.email 
                   FROM reset_tokens rt 
                   JOIN users u ON rt.user_id = u.id 
                   WHERE rt.token = ?""",
                (reset_token,)
            ).fetchone()
            
            if not token_row:
                raise SecurityError("Invalid reset token")
                
            if token_row['used']:
                raise SecurityError("Reset token already used")
                
            # Check token expiration
            created_at = datetime.fromisoformat(token_row['created_at'])
            if datetime.now() - created_at > self.reset_token_expiry:
                raise SecurityError("Reset token expired")
                
            # Update password
            new_password_hash = self._hash_password(new_password)
            conn.execute(
                "UPDATE users SET password_hash = ?, failed_login_attempts = 0, locked_until = NULL WHERE id = ?",
                (new_password_hash, token_row['user_id'])
            )
            
            # Mark token as used
            conn.execute(
                "UPDATE reset_tokens SET used = TRUE WHERE token = ?",
                (reset_token,)
            )
            
        logging.info(f"Password reset successful for user {token_row['user_id']}")
        return {"message": "Password reset successful"}
        
    def get_user_data(self, user_id: int, requesting_user_id: int) -> Optional[Dict[str, Any]]:
        """Get user data with proper authorization"""
        # Authorization check - users can only access their own data
        if user_id != requesting_user_id:
            logging.warning(f"Unauthorized access attempt: user {requesting_user_id} tried to access user {user_id}")
            raise SecurityError("Unauthorized access")
            
        with self._get_db_connection() as conn:
            user_row = conn.execute(
                "SELECT id, email, created_at, last_login FROM users WHERE id = ?",
                (user_id,)
            ).fetchone()
            
            if not user_row:
                return None
                
            return {
                'id': user_row['id'],
                'email': user_row['email'],
                'created_at': user_row['created_at'],
                'last_login': user_row['last_login']
            }
            
    def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Verify JWT token and return user data"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            raise SecurityError("Token expired")
        except jwt.InvalidTokenError:
            raise SecurityError("Invalid token")
```

#### Security Test Suite
```python
import pytest
import tempfile
import os
from unittest.mock import Mock
import time

class TestUserManagerSecurity:
    
    @pytest.fixture
    def redis_mock(self):
        mock = Mock()
        mock.get.return_value = None  # No rate limiting by default
        mock.setex.return_value = True
        mock.incr.return_value = 1
        return mock
        
    @pytest.fixture
    def user_manager(self, redis_mock):
        db_path = tempfile.mktemp()
        manager = UserManager(db_path, "test_secret_key_at_least_32_chars", redis_mock)
        yield manager
        if os.path.exists(db_path):
            os.unlink(db_path)
            
    def test_sql_injection_prevention(self, user_manager):
        """Test that SQL injection attempts are blocked"""
        malicious_email = "'; DROP TABLE users; --"
        
        with pytest.raises(SecurityError, match="Invalid email format"):
            user_manager.register_user(malicious_email, "ValidPass123!", {})
            
    def test_password_strength_validation(self, user_manager):
        """Test password strength requirements"""
        weak_passwords = [
            "123",  # Too short
            "password",  # No uppercase, numbers, symbols
            "PASSWORD123",  # No lowercase, symbols
            "Password",  # No numbers, symbols
            "Password123"  # No symbols
        ]
        
        for weak_pass in weak_passwords:
            with pytest.raises(SecurityError, match="Password does not meet security requirements"):
                user_manager.register_user("test@example.com", weak_pass, {})
                
    def test_strong_password_accepted(self, user_manager):
        """Test that strong passwords are accepted"""
        strong_password = "StrongPass123!"
        result = user_manager.register_user("test@example.com", strong_password, {})
        assert result["email"] == "test@example.com"
        
    def test_rate_limiting_registration(self, user_manager, redis_mock):
        """Test rate limiting prevents spam registration"""
        redis_mock.get.return_value = b'3'  # Max attempts reached
        
        with pytest.raises(SecurityError, match="Too many registration attempts"):
            user_manager.register_user("spam@example.com", "ValidPass123!", {})
            
    def test_account_lockout_after_failed_attempts(self, user_manager):
        """Test account lockout after repeated failed login attempts"""
        # Register user first
        user_manager.register_user("test@example.com", "ValidPass123!", {})
        
        # Attempt multiple failed logins
        for i in range(5):
            result = user_manager.authenticate_user("test@example.com", "wrongpassword")
            assert result is None
            
        # Next attempt should trigger lockout
        with pytest.raises(SecurityError, match="Account is temporarily locked"):
            user_manager.authenticate_user("test@example.com", "ValidPass123!")
            
    def test_timing_attack_prevention(self, user_manager):
        """Test that authentication takes similar time for valid and invalid users"""
        # Register a user
        user_manager.register_user("test@example.com", "ValidPass123!", {})
        
        # Time authentication for existing user with wrong password
        start = time.time()
        user_manager.authenticate_user("test@example.com", "wrongpassword")
        existing_user_time = time.time() - start
        
        # Time authentication for non-existing user
        start = time.time()
        user_manager.authenticate_user("nonexistent@example.com", "wrongpassword")
        nonexistent_user_time = time.time() - start
        
        # Times should be similar (within 0.1 seconds)
        assert abs(existing_user_time - nonexistent_user_time) < 0.1
        
    def test_password_reset_token_security(self, user_manager):
        """Test password reset token generation and validation"""
        # Register user
        user_manager.register_user("test@example.com", "ValidPass123!", {})
        
        # Generate reset token
        token = user_manager.generate_reset_token("test@example.com")
        assert len(token) >= 32  # Secure token length
        
        # Use token to reset password
        result = user_manager.reset_password(token, "NewValidPass123!")
        assert result["message"] == "Password reset successful"
        
        # Token should be single-use
        with pytest.raises(SecurityError, match="Reset token already used"):
            user_manager.reset_password(token, "AnotherPass123!")
            
    def test_authorization_enforcement(self, user_manager):
        """Test that users can only access their own data"""
        # Register two users
        user1 = user_manager.register_user("user1@example.com", "ValidPass123!", {})
        user2 = user_manager.register_user("user2@example.com", "ValidPass123!", {})
        
        user1_id = user1["user_id"]
        user2_id = user2["user_id"]
        
        # User should be able to access their own data
        data = user_manager.get_user_data(user1_id, user1_id)
        assert data["email"] == "user1@example.com"
        
        # User should not be able to access other user's data
        with pytest.raises(SecurityError, match="Unauthorized access"):
            user_manager.get_user_data(user2_id, user1_id)
            
    def test_jwt_token_expiration(self, user_manager):
        """Test JWT token expiration handling"""
        # Register and authenticate user
        user_manager.register_user("test@example.com", "ValidPass123!", {})
        auth_result = user_manager.authenticate_user("test@example.com", "ValidPass123!")
        
        token = auth_result["token"]
        
        # Token should be valid initially
        payload = user_manager.verify_token(token)
        assert payload["email"] == "test@example.com"
        
        # Mock an expired token by creating one with past expiration
        import jwt
        from datetime import datetime, timedelta
        
        expired_payload = {
            'user_id': 1,
            'email': 'test@example.com',
            'exp': datetime.utcnow() - timedelta(hours=1),  # Expired
            'iat': datetime.utcnow() - timedelta(hours=2)
        }
        
        expired_token = jwt.encode(expired_payload, user_manager.secret_key, algorithm='HS256')
        
        with pytest.raises(SecurityError, match="Token expired"):
            user_manager.verify_token(expired_token)
```

### Lab 4 Exemplar: Responsible AI Coding Policy

#### Financial Services Team Policy Example
```markdown
# Responsible AI Coding Policy - Financial Services Division

## 1. AI Tool Selection & Approval

### Approved AI Tools
- **GitHub Copilot Enterprise**: Code completion and generation
- **SonarQube AI**: Security vulnerability detection
- **Tabnine Pro**: Code completion with on-premises deployment

### Evaluation Criteria for New Tools
- [ ] **Data Residency**: Tool must process data within approved jurisdictions
- [ ] **SOC 2 Type II Compliance**: Vendor must provide current certification
- [ ] **Financial Industry Certification**: PCI DSS, SOX compliance where applicable
- [ ] **Source Code Confidentiality**: No code used for model training
- [ ] **Audit Trail**: Complete logging of AI interactions and suggestions

### Prohibited Tools
- Free/consumer AI tools (ChatGPT free tier, public GitHub Copilot)
- Tools without enterprise data protection
- Any tool that trains on customer code

## 2. Code Provenance & IP Protection

### Attribution Requirements
```python
"""
AI-Generated Code Attribution
Generated by: GitHub Copilot Enterprise v1.2.3
Date: 2025-11-12
Reviewed by: [Developer Name]
Modified: [Description of manual changes]
Business Logic Verification: [Manager Name]
Security Review: [Security Team Member]
"""
```

### License Compliance Process
1. **Pre-commit scanning**: Automated license detection on all AI-generated code
2. **Quarterly audits**: Manual review of AI-generated components
3. **Legal review**: Any GPL or copyleft licenses require legal approval
4. **Documentation**: Maintain SBOM (Software Bill of Materials) for all dependencies

### IP Risk Assessment Matrix
| Risk Level | Code Complexity | Business Criticality | Review Required |
|------------|----------------|---------------------|-----------------|
| Low | Simple utilities | Non-customer facing | Peer review |
| Medium | Business logic | Customer facing | Senior dev + security |
| High | Core algorithms | Payment processing | Architecture board |
| Critical | Proprietary IP | Regulatory compliance | Legal + CTO approval |

## 3. Quality & Security Gates

### Mandatory Review Process
```mermaid
graph TD
    A[AI Code Generated] --> B[Automated Security Scan]
    B --> C{Critical Vulnerabilities?}
    C -->|Yes| D[Block Commit]
    C -->|No| E[Peer Code Review]
    E --> F{Business Logic Review Needed?}
    F -->|Yes| G[Senior Developer Review]
    F -->|No| H[Automated Testing]
    G --> H
    H --> I{Tests Pass?}
    I -->|No| D
    I -->|Yes| J[Security Team Review]
    J --> K{Security Approved?}
    K -->|No| D
    K -->|Yes| L[Merge to Main]
```

### Security Scanning Requirements
- **SAST**: SonarQube with financial services ruleset
- **Dependency Check**: OWASP dependency scanner
- **Secrets Detection**: GitLeaks for credential scanning
- **License Compliance**: FOSSA or BlackDuck scanning

### Performance Requirements
- AI-generated code must meet same performance benchmarks as human code
- Database queries: <100ms for 95th percentile
- API responses: <500ms for customer-facing endpoints
- Memory usage: No memory leaks detected in 24-hour stress test

## 4. Training & Competency Requirements

### AI Literacy Standards
All developers must complete:
- [ ] "Secure AI-Assisted Development" (8-hour course)
- [ ] "Financial Services Security Requirements" (4-hour course)
- [ ] "Code Review for AI-Generated Code" (2-hour workshop)
- [ ] Monthly "AI Security Update" briefings

### Code Review Competencies
Reviewers must demonstrate ability to:
- Identify AI-generated code patterns and potential issues
- Validate business logic correctness in financial calculations
- Recognize security anti-patterns in authentication/authorization
- Assess compliance with financial industry regulations

### Ongoing Education
- Quarterly threat modeling workshops
- Annual penetration testing of AI-enhanced applications
- Conference attendance: RSA, BSides, or equivalent security events
- Internal "AI Incident Learning" sessions

## 5. Incident Response & Audit

### AI-Related Security Incident Classification
**Severity 1 - Critical**
- AI-generated code caused customer data breach
- Regulatory compliance violation due to AI code
- Financial calculation errors in production

**Severity 2 - High**  
- Unauthorized data access through AI-generated code
- Performance degradation affecting customer experience
- License violation through AI code usage

**Severity 3 - Medium**
- Security vulnerability in AI-generated code (non-exploited)
- Code quality issues requiring significant refactoring
- Developer productivity tool misuse

### Incident Response Process
1. **Immediate**: Disable affected AI tools if necessary
2. **Investigation**: Trace AI-generated code involvement
3. **Containment**: Roll back or patch affected systems
4. **Root Cause**: Analyze AI tool configuration and usage
5. **Remediation**: Update policies and training as needed
6. **Documentation**: Update incident response playbooks

### Audit Trail Requirements
Must maintain for 7 years:
- All AI tool interactions and code suggestions
- Code review decisions and approvers
- Security scan results and remediation actions
- Training completion records
- Policy exception approvals

### Compliance Reporting
**Monthly Reports**:
- AI code generation volume and acceptance rates
- Security vulnerabilities found in AI-generated code
- License compliance status
- Training completion rates

**Quarterly Reports**:
- AI tool ROI analysis (productivity vs. security costs)
- Policy violation incidents and trends
- Benchmark comparison with industry standards
- Regulatory compliance assessment

## 6. Implementation Timeline

### Phase 1 (Months 1-2): Foundation
- [ ] Deploy approved AI tools with enterprise settings
- [ ] Implement automated security scanning pipeline
- [ ] Train initial development team leads
- [ ] Establish code review processes

### Phase 2 (Months 3-4): Scaling
- [ ] Roll out to all development teams
- [ ] Implement advanced monitoring and reporting
- [ ] Complete comprehensive team training
- [ ] Establish incident response procedures

### Phase 3 (Months 5-6): Optimization
- [ ] Fine-tune security rules based on false positives
- [ ] Optimize AI tool configurations for productivity
- [ ] Implement advanced compliance reporting
- [ ] Conduct first quarterly policy review

## 7. Success Metrics

### Security Metrics
- **Target**: Zero critical security vulnerabilities in AI-generated production code
- **Measurement**: Monthly vulnerability assessments
- **Threshold**: >2 critical vulnerabilities triggers policy review

### Quality Metrics
- **Target**: AI-generated code defect rate <2% (same as human-written code)
- **Measurement**: Post-release defect tracking
- **Threshold**: >5% defect rate triggers additional training

### Compliance Metrics
- **Target**: 100% license compliance for AI-generated code
- **Measurement**: Automated scanning + quarterly audits
- **Threshold**: Any GPL violation triggers immediate investigation

### Productivity Metrics
- **Target**: 20% increase in feature delivery velocity
- **Measurement**: Story points completed per sprint
- **Balance**: Security metrics must not degrade

## 8. Policy Review & Updates

### Regular Review Schedule
- **Monthly**: Metrics review and trend analysis
- **Quarterly**: Policy effectiveness assessment
- **Annually**: Comprehensive policy revision
- **Ad-hoc**: Following security incidents or regulatory changes

### Stakeholders
- **Policy Owner**: Chief Information Security Officer
- **Technical Review**: Lead Software Architect
- **Business Review**: VP of Product Development
- **Compliance Review**: Chief Compliance Officer
- **Legal Review**: Associate General Counsel

This policy is effective as of [DATE] and supersedes all previous AI coding guidelines.
```

These exemplars provide concrete, realistic examples that demonstrate both common AI-generated code issues and proper secure implementation patterns. They can be used as teaching materials, assessment criteria, or starting points for participants to build upon during the course activities.