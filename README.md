# 🏦 ATM Machine Simulation

A professional, console-based ATM system built with Python using Object-Oriented Programming principles. This project demonstrates secure authentication, transaction management, and comprehensive logging capabilities.

---

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Sample Accounts](#-sample-accounts)
- [System Architecture](#-system-architecture)
- [Technical Details](#-technical-details)
- [Security Features](#-security-features)
- [Sample Output](#-sample-output)

---

## ✨ Features

### Core Functionality
- ✅ **User Authentication** - Secure login with account number and 4-digit PIN
- ✅ **Balance Inquiry** - Check current account balance
- ✅ **Cash Withdrawal** - Withdraw money with validation
- ✅ **Deposit Money** - Deposit cash to account
- ✅ **Change PIN** - Update ATM PIN securely
- ✅ **Mini Statement** - View last 5 transactions

### Security & Validation
- 🔐 Maximum 3 login attempts (account locks after)
- 🔐 Input validation (no negative amounts, proper formats)
- 🔐 Minimum balance enforcement (₹500)
- 🔐 Withdrawal limit (₹50,000 per transaction)
- 🔐 PIN confirmation on changes

### Transaction Logging
- 📊 Complete transaction history with timestamps
- 📊 Transaction types: deposit, withdraw, balance_check, pin_change
- 📊 Balance tracking after each transaction
- 📊 Persistent storage in JSON format

---

## 📁 Project Structure

```
atm-machine-simulation/
│
├── main.py                 # Application entry point
├── atm.py                  # ATM class (core business logic)
├── user.py                 # User & UserManager classes
├── transactions.py         # Transaction & TransactionManager classes
├── utils.py                # Utilities (validation, file I/O, display)
│
├── data/
│   ├── users.json          # User account data
│   └── transactions.json   # Transaction logs
│
└── README.md               # Documentation (this file)
```

### Module Breakdown

| Module | Purpose | Key Classes |
|--------|---------|-------------|
| `main.py` | Entry point | - |
| `atm.py` | ATM operations | `ATM` |
| `user.py` | User management | `User`, `UserManager` |
| `transactions.py` | Transaction handling | `Transaction`, `TransactionManager` |
| `utils.py` | Helper functions | `FileManager`, `Validator`, `Display` |

---

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)

### Setup Steps

1. **Clone or Download** the project:
```bash
git clone <repository-url>
cd atm-machine-simulation
```

2. **Verify Python Installation**:
```bash
python --version
# or
python3 --version
```

3. **Ensure Data Directory Exists** (auto-created on first run):
```bash
mkdir -p data
```

---

## 💻 Usage

### Running the Application

```bash
python main.py
```

Or on some systems:
```bash
python3 main.py
```

### User Flow

1. **Login** - Enter account number and PIN
2. **Main Menu** - Select operation (1-6)
3. **Perform Transaction** - Follow on-screen prompts
4. **Exit** - Option 6 to logout

---

## 🔑 Sample Accounts

Two demo accounts are pre-configured:

| Account Number | PIN  | Name | Initial Balance |
|----------------|------|------|----------------|
| 1234567890 | 1234 | John Doe | ₹50,000.00 |
| 9876543210 | 5678 | Jane Smith | ₹75,500.50 |

**Test the system with these credentials!**

---

## 🏗️ System Architecture

### Design Patterns Used

1. **Object-Oriented Programming**
   - Encapsulation: Each class handles its own data
   - Separation of Concerns: Clear module responsibilities

2. **Data Persistence**
   - JSON-based storage for users and transactions
   - Efficient O(1) user lookup using dictionary indexing

3. **Input Validation**
   - Centralized validation in `Validator` class
   - Type checking and format verification

### Data Flow

```
User Input → Validation → Business Logic → Data Update → Transaction Log → Response
```

### Class Relationships

```
ATM
├── Uses → UserManager (authentication, user operations)
├── Uses → TransactionManager (logging)
└── Operates on → User (current logged-in user)

UserManager
├── Manages → User objects
└── Uses → FileManager (load/save users)

TransactionManager
├── Creates → Transaction objects
└── Uses → FileManager (load/save transactions)
```

---

## 🔧 Technical Details

### Performance Optimizations

1. **Fast User Lookup** - O(1) dictionary-based indexing
   ```python
   user_index = {account_number: index}  # Direct access
   ```

2. **Efficient Transaction Filtering**
   - List comprehension for filtering
   - Sorted by timestamp (newest first)

3. **Minimal File I/O**
   - Data loaded once per session
   - Updates written immediately

### Data Schema

#### users.json
```json
{
  "users": [
    {
      "account_number": "1234567890",
      "name": "John Doe",
      "pin": "1234",
      "balance": 50000.00,
      "is_locked": false,
      "failed_attempts": 0,
      "created_at": "2024-01-15T10:30:00"
    }
  ]
}
```

#### transactions.json
```json
{
  "transactions": [
    {
      "account_number": "1234567890",
      "transaction_type": "withdraw",
      "amount": 5000.00,
      "balance_after": 45000.00,
      "timestamp": "2024-02-01T14:30:45.123456"
    }
  ]
}
```

---

## 🛡️ Security Features

### Authentication
- Account number validation (10 digits only)
- PIN validation (4 digits only)
- Maximum 3 failed attempts before account lock

### Transaction Security
- Withdrawal limit: ₹50,000 per transaction
- Minimum balance enforcement: ₹500
- Negative amount prevention
- Balance verification before withdrawal

### Input Validation
- Type checking (numeric/string)
- Range validation
- Format verification
- SQL injection prevention (JSON-based storage)

---

## 📺 Sample Output

### Successful Login
```
==================================================
              USER LOGIN
==================================================

📝 Please enter your credentials

Account Number (10 digits): 1234567890

PIN (4 digits): 1234

✅ Login successful.
👤 Welcome, John Doe!
```

### Balance Inquiry
```
==================================================
           BALANCE INQUIRY
==================================================

💰 Current Balance: ₹50,000.00
```

### Cash Withdrawal
```
==================================================
          CASH WITHDRAWAL
==================================================

💰 Available Balance: ₹50,000.00
📊 Withdrawal Limit: ₹50,000.00
⚠️  Minimum Balance: ₹500.00
--------------------------------------------------

Enter withdrawal amount: 5000

✅ Withdrawal successful!
💵 Amount Withdrawn: ₹5,000.00
💰 New Balance: ₹45,000.00
```

### Mini Statement
```
==================================================
            MINI STATEMENT
==================================================

Date & Time              Type            Amount          Balance        
--------------------------------------------------
01-Feb-2024 02:30 PM     Withdraw        -₹5,000.00      ₹45,000.00     
01-Feb-2024 02:25 PM     Deposit         +₹10,000.00     ₹50,000.00     
01-Feb-2024 02:20 PM     Balance Check   N/A             ₹40,000.00     
--------------------------------------------------

📊 Showing last 3 transaction(s)
```

### Failed Login (Account Lock)
```
==================================================
              USER LOGIN
==================================================

📝 Please enter your credentials

Account Number (10 digits): 1234567890

PIN (4 digits): 9999

❌ Incorrect PIN. 2 attempt(s) remaining.
```

---

## 🎓 Learning Outcomes

This project demonstrates:

1. **OOP Principles**
   - Classes and objects
   - Encapsulation and data hiding
   - Class methods and static methods

2. **Data Structures**
   - Dictionaries for fast lookup
   - Lists for transaction history
   - JSON for data persistence

3. **Error Handling**
   - Input validation
   - Exception handling
   - User-friendly error messages

4. **File Operations**
   - Reading/writing JSON
   - Data persistence
   - File structure management

5. **Security Concepts**
   - Authentication
   - Authorization
   - Input sanitization

---

## 🔮 Future Enhancements

Potential improvements:

- [ ] Add account creation functionality
- [ ] Implement transaction receipts (text files)
- [ ] Add transfer money between accounts
- [ ] Implement account statement export (CSV/PDF)
- [ ] Add admin panel for user management
- [ ] Implement encryption for sensitive data
- [ ] Add multi-currency support
- [ ] Create GUI version (Tkinter/PyQt)
- [ ] Add database support (SQLite/MySQL)
- [ ] Implement email notifications

---

## 👨‍💻 Development Notes

### Best Practices Followed

✅ Modular code structure  
✅ Clear separation of concerns  
✅ Comprehensive input validation  
✅ Meaningful variable/function names  
✅ Docstrings for all classes/methods  
✅ Error handling and user feedback  
✅ Efficient data structures  
✅ No hardcoded values (constants used)  

---

## 📝 License

This project is created for educational purposes.

---

## 🤝 Contributing

This is an educational project. Feel free to:
- Report bugs
- Suggest features
- Submit improvements

---

## 📧 Contact

For questions or feedback about this project, please create an issue in the repository.

---

**Happy Coding! 🚀**
