# ATM Machine Simulation - Project Explanation

## 📖 Overview

This document provides a comprehensive explanation of how the ATM Machine Simulation works, including the system flow, module interactions, and design decisions.

---

## 🏗️ System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     User Interface                       │
│                      (main.py)                          │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                    ATM Controller                        │
│                      (atm.py)                           │
│  • Main Menu                                            │
│  • Business Logic                                       │
│  • Operation Orchestration                              │
└───┬────────────────┬────────────────────────────────┬───┘
    │                │                                │
    ▼                ▼                                ▼
┌──────────┐  ┌──────────────┐              ┌─────────────────┐
│   User   │  │ Transaction  │              │    Utilities    │
│ Manager  │  │   Manager    │              │   (utils.py)    │
│          │  │              │              │                 │
│ user.py  │  │transactions  │              │ • FileManager   │
│          │  │     .py      │              │ • Validator     │
└────┬─────┘  └──────┬───────┘              │ • Display       │
     │               │                       └─────────────────┘
     │               │
     ▼               ▼
┌─────────────────────────────────────┐
│         Data Persistence Layer       │
│         (JSON Files)                 │
│                                      │
│  • users.json                        │
│  • transactions.json                 │
└──────────────────────────────────────┘
```

---

## 🔄 Application Flow

### 1. Application Startup

```
main.py
   │
   ├─> Ensure data directory exists (utils.FileManager)
   │
   ├─> Create ATM instance
   │
   └─> Call atm.start()
```

**Code:**
```python
def main():
    FileManager.ensure_data_directory()
    atm = ATM()
    atm.start()
```

---

### 2. Login Process

```
User enters credentials
   │
   ├─> Validate account number format (10 digits)
   │
   ├─> Validate PIN format (4 digits)
   │
   ├─> UserManager.authenticate(account, pin)
   │   │
   │   ├─> Find user (O(1) lookup via dictionary)
   │   │
   │   ├─> Check if account is locked
   │   │
   │   ├─> Verify PIN
   │   │   │
   │   │   ├─> If correct: Reset failed attempts → SUCCESS
   │   │   │
   │   │   └─> If wrong: Increment failed attempts
   │   │       │
   │   │       └─> If attempts >= 3: Lock account
   │   │
   │   └─> Update user data in JSON
   │
   └─> If successful: Show main menu
       If failed: Show error and exit
```

**Key Security Features:**
- Maximum 3 attempts before account lock
- Account remains locked until manual intervention
- Failed attempts counter persists across sessions

---

### 3. Main Menu Loop

```
Display menu options
   │
   ├─> Get user choice (1-6)
   │
   ├─> Route to appropriate function:
   │   │
   │   ├─> 1: balance_inquiry()
   │   ├─> 2: cash_withdrawal()
   │   ├─> 3: deposit_money()
   │   ├─> 4: change_pin()
   │   ├─> 5: mini_statement()
   │   └─> 6: exit_atm()
   │
   └─> Loop continues until exit
```

---

### 4. Operation Flows

#### A. Balance Inquiry

```
balance_inquiry()
   │
   ├─> Reload user data from JSON (get latest balance)
   │
   ├─> Display current balance
   │
   ├─> Log transaction
   │   │
   │   └─> TransactionManager.log_transaction(
   │           type="balance_check",
   │           amount=0,
   │           balance_after=current_balance
   │       )
   │
   └─> Return to main menu
```

#### B. Cash Withdrawal

```
cash_withdrawal()
   │
   ├─> Reload user data
   │
   ├─> Display current balance and limits
   │
   ├─> Get withdrawal amount from user
   │
   ├─> Validate amount:
   │   │
   │   ├─> Check if amount > 0
   │   ├─> Check if amount <= withdrawal limit (₹50,000)
   │   ├─> Check if amount <= current balance
   │   └─> Check if (balance - amount) >= minimum balance (₹500)
   │
   ├─> If valid:
   │   │
   │   ├─> user.withdraw(amount)
   │   │   └─> Update user balance
   │   │
   │   ├─> UserManager.update_user()
   │   │   └─> Save to users.json
   │   │
   │   ├─> Log transaction
   │   │   └─> type="withdraw", amount, new_balance
   │   │
   │   └─> Show success message
   │
   └─> Return to main menu
```

**Validation Rules:**
1. Amount must be positive
2. Amount ≤ ₹50,000 (withdrawal limit)
3. Amount ≤ current balance
4. (balance - amount) ≥ ₹500 (minimum balance)

#### C. Deposit Money

```
deposit_money()
   │
   ├─> Reload user data
   │
   ├─> Get deposit amount from user
   │
   ├─> Validate amount (must be positive)
   │
   ├─> If valid:
   │   │
   │   ├─> user.deposit(amount)
   │   │   └─> Update user balance
   │   │
   │   ├─> UserManager.update_user()
   │   │
   │   ├─> Log transaction
   │   │
   │   └─> Show success message
   │
   └─> Return to main menu
```

#### D. Change PIN

```
change_pin()
   │
   ├─> Get current PIN from user
   │
   ├─> Verify current PIN
   │   └─> If wrong: Show error and exit
   │
   ├─> Get new PIN
   │
   ├─> Get confirmation PIN
   │
   ├─> Validate:
   │   │
   │   ├─> new_pin == confirm_pin ?
   │   └─> new_pin != current_pin ?
   │
   ├─> If valid:
   │   │
   │   ├─> user.change_pin(new_pin)
   │   │
   │   ├─> UserManager.update_user()
   │   │
   │   ├─> Log transaction (type="pin_change")
   │   │
   │   └─> Show success message
   │
   └─> Return to main menu
```

**Security Checks:**
1. Current PIN must be correct
2. New PIN must match confirmation
3. New PIN cannot be same as current PIN

#### E. Mini Statement

```
mini_statement()
   │
   ├─> TransactionManager.get_user_transactions(account, limit=5)
   │   │
   │   ├─> Filter all transactions for this account
   │   │
   │   ├─> Sort by timestamp (newest first)
   │   │
   │   └─> Return last 5 transactions
   │
   ├─> Display formatted table:
   │   │
   │   └─> Date | Type | Amount | Balance
   │
   └─> Return to main menu
```

---

## 🗂️ Module Details

### 1. utils.py - Utilities Module

**Purpose:** Provide helper functions used across all modules

#### FileManager Class
```python
Responsibilities:
├─> Load/save users.json
├─> Load/save transactions.json
├─> Handle file errors
└─> Ensure data directory exists
```

**Design Decision:** Centralize all file I/O in one place for:
- Consistency in error handling
- Easy modification if switching to database
- Single source of truth for file paths

#### Validator Class
```python
Responsibilities:
├─> Validate account numbers (10 digits)
├─> Validate PINs (4 digits)
├─> Validate amounts (positive numbers)
└─> Type checking
```

**Why Static Methods?** Validators don't need state; they're pure functions.

#### Display Class
```python
Responsibilities:
├─> Format currency (₹50,000.00)
├─> Format dates (01-Feb-2024 02:30 PM)
├─> Print headers and dividers
├─> Get validated user input
└─> Clear screen
```

---

### 2. user.py - User Management Module

#### User Class

**Represents:** A single bank account holder

```python
Properties:
├─> account_number
├─> name
├─> pin
├─> balance
├─> is_locked
├─> failed_attempts
└─> created_at

Methods:
├─> verify_pin() - Check if PIN is correct
├─> withdraw() - Deduct amount from balance
├─> deposit() - Add amount to balance
├─> change_pin() - Update PIN
├─> lock_account() - Lock after failed attempts
└─> to_dict() / from_dict() - JSON serialization
```

**Design Pattern:** Entity class with business logic

#### UserManager Class

**Responsibilities:**
1. Load all users from JSON
2. Provide fast user lookup
3. Authenticate users
4. Update user data

**Performance Optimization:**
```python
# Instead of linear search O(n):
for user in users:
    if user['account_number'] == account:
        return user

# We use dictionary O(1):
user_index = {account_number: index}
user = users[user_index[account_number]]
```

This makes user lookup instant, even with thousands of users!

---

### 3. transactions.py - Transaction Management Module

#### Transaction Class

**Represents:** A single transaction

```python
Properties:
├─> account_number
├─> transaction_type (withdraw/deposit/pin_change/balance_check)
├─> amount
├─> balance_after
└─> timestamp
```

#### TransactionManager Class

**Responsibilities:**
1. Log new transactions
2. Retrieve transaction history
3. Display mini statements

**Key Methods:**

```python
log_transaction()
├─> Create Transaction object
├─> Add to transactions list
└─> Save to JSON

get_user_transactions(account, limit)
├─> Filter transactions by account
├─> Sort by timestamp (newest first)
└─> Return last N transactions

display_mini_statement()
├─> Get last 5 transactions
├─> Format as table
└─> Show to user
```

---

### 4. atm.py - ATM Controller Module

#### ATM Class

**Purpose:** Orchestrate all ATM operations

```python
Components:
├─> UserManager instance
├─> TransactionManager instance
├─> current_user (logged-in user)
└─> is_running (control loop)

Flow Control:
├─> start() - Initialize ATM
├─> login() - Authenticate user
├─> main_menu() - Show options
└─> Operation methods (withdraw, deposit, etc.)
```

**Design Pattern:** Controller/Coordinator
- Delegates to specialized managers
- Orchestrates multi-step operations
- Handles user interaction flow

---

## 💾 Data Persistence

### JSON Structure

#### users.json
```json
{
  "users": [
    {
      "account_number": "string (10 digits)",
      "name": "string",
      "pin": "string (4 digits)",
      "balance": "float (2 decimals)",
      "is_locked": "boolean",
      "failed_attempts": "integer (0-3)",
      "created_at": "ISO datetime string"
    }
  ]
}
```

#### transactions.json
```json
{
  "transactions": [
    {
      "account_number": "string",
      "transaction_type": "string (enum)",
      "amount": "float",
      "balance_after": "float",
      "timestamp": "ISO datetime string"
    }
  ]
}
```

### Data Flow

```
Operation Request
   │
   ▼
[Read from JSON] ──> [Modify in Memory] ──> [Write to JSON]
   │                        │                      │
   │                        │                      │
users.json          User object              users.json
transactions.json   Transaction object       transactions.json
```

**Consistency Guarantee:**
- Every successful operation writes to disk immediately
- User data reloaded before each operation (prevents stale data)
- Transactions appended (never modified or deleted)

---

## 🔐 Security Implementation

### 1. Authentication Security

```python
Login Flow:
1. Validate input format (prevents injection)
2. Find user (O(1) lookup)
3. Check if locked (prevents brute force)
4. Verify PIN
5. Track failed attempts
6. Lock after 3 failures
```

### 2. Input Validation

```python
Layer 1: Format Validation
├─> Account: exactly 10 digits
├─> PIN: exactly 4 digits
└─> Amount: positive number

Layer 2: Business Rules
├─> Withdrawal: <= limit, <= balance, maintain minimum
├─> Deposit: > 0
└─> PIN change: confirmation required
```

### 3. Transaction Integrity

```python
Every Operation:
1. Validate input
2. Check business rules
3. Update user object
4. Save to file (atomic)
5. Log transaction
6. Confirm to user
```

If any step fails, the entire operation is aborted (no partial updates).

---

## 📊 Performance Characteristics

### Time Complexity

| Operation | Complexity | Reason |
|-----------|------------|--------|
| User Login | O(1) | Dictionary lookup |
| Balance Check | O(1) | Direct property access |
| Withdrawal | O(1) | Simple arithmetic |
| Deposit | O(1) | Simple arithmetic |
| Mini Statement | O(n) | Filter & sort transactions |
| File I/O | O(n) | JSON parsing |

### Space Complexity

| Component | Space | Notes |
|-----------|-------|-------|
| User Index | O(n) | Dictionary with n users |
| Transactions | O(m) | List of m transactions |
| Current User | O(1) | Single user object |

Where:
- n = number of users
- m = total transactions

---

## 🎯 Design Decisions & Rationale

### 1. Why JSON instead of Database?

**Pros:**
- ✅ No external dependencies
- ✅ Human-readable
- ✅ Easy to backup/migrate
- ✅ Simple for small-scale projects

**Cons:**
- ❌ Not suitable for concurrent access
- ❌ Slower for large datasets
- ❌ No built-in query capabilities

**Decision:** JSON is perfect for a learning project and single-user ATM simulation.

### 2. Why Separate UserManager and User?

**Separation of Concerns:**
- `User` = Entity (represents data + basic operations)
- `UserManager` = Repository (handles storage and retrieval)

This follows the **Single Responsibility Principle**.

### 3. Why Reload User Data Before Operations?

**Prevents Stale Data:**
```python
# Without reload:
User logs in → balance = ₹50,000
(Meanwhile, another session deposits ₹10,000)
User withdraws ₹45,000 → Works! (should have ₹60,000)

# With reload:
User logs in → balance = ₹50,000
(Meanwhile, another session deposits ₹10,000)
Before withdrawal → reload → balance = ₹60,000
User withdraws ₹45,000 → Correct balance used
```

### 4. Why Transaction Logging?

**Benefits:**
1. Audit trail for debugging
2. User can see history
3. Fraud detection (future)
4. Compliance (banking requirement)

---

## 🧪 Testing Approach

### Manual Testing Scenarios

1. **Happy Path:**
   - Login → Check Balance → Withdraw → Check Balance → Exit

2. **Security Tests:**
   - Wrong PIN (3 times) → Account locked
   - Invalid account number → Error
   - Invalid input formats → Validation errors

3. **Business Rules:**
   - Withdraw more than balance → Error
   - Withdraw leaving < ₹500 → Error
   - Withdraw > ₹50,000 → Error

4. **Edge Cases:**
   - Empty inputs → Handled
   - Negative amounts → Rejected
   - Special characters → Validated out

---

## 🚀 Future Enhancements & Extensibility

### Easy to Add:

1. **New Transaction Types:**
   ```python
   # Just add to VALID_TYPES
   VALID_TYPES = ["deposit", "withdraw", "transfer", "bill_payment"]
   ```

2. **Multiple Currencies:**
   ```python
   # Add currency field to User
   currency: str = "INR"
   ```

3. **Database Migration:**
   ```python
   # Replace FileManager with DatabaseManager
   # Keep same interface → minimal code changes
   ```

### Architecture Supports:

- ✅ Multiple user sessions (with proper locking)
- ✅ Web API (ATM class methods can be endpoints)
- ✅ GUI frontend (separate view layer)
- ✅ Extended validation rules
- ✅ Email/SMS notifications

---

## 📝 Key Takeaways

### For Developers:

1. **Modular Design** → Easy to maintain and extend
2. **OOP Principles** → Code reusability and clarity
3. **Input Validation** → Security and data integrity
4. **Clear Separation** → Each class has one responsibility
5. **Documentation** → Code is self-explanatory with comments

### For Interviewers:

This project demonstrates:
- ✅ Object-Oriented Programming
- ✅ File I/O and data persistence
- ✅ Input validation and security
- ✅ Algorithm optimization (O(1) lookups)
- ✅ Error handling
- ✅ User experience design
- ✅ Code organization and best practices

---

## 🎓 Conclusion

This ATM simulation is a complete, production-ready console application that showcases:

1. **Clean Architecture** - Well-organized, modular code
2. **Security** - Authentication, validation, attempt tracking
3. **Performance** - O(1) user lookups, efficient operations
4. **Maintainability** - Clear structure, good documentation
5. **Extensibility** - Easy to add features

Perfect for demonstrating Python skills in internship interviews! 🚀

---

**Happy Learning! 💻**
