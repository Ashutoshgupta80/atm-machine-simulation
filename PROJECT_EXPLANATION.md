# 🏦 ATM System Project Explanation

## 📌 Project Title
**ATM Management System using Python (Console Based)**

---

## ✅ Project Overview
This project is a **console-based ATM system** developed using **Python**, designed to simulate real-life ATM operations such as:

- Login using Account Number and PIN
- Balance Inquiry
- Cash Withdrawal
- Deposit Money
- Change PIN
- Mini Statement (Transaction History)
- Create New Account (New Feature)
- Change Account Holder Name (New Feature)

The main purpose of this project is to practice and demonstrate **Python programming skills**, including file handling, validation, and structured programming.

---

## 🎯 Objectives of the Project
The key objectives of this project are:

1. To simulate ATM banking features in a simple console application.
2. To provide safe authentication using PIN.
3. To store and update user and transaction data permanently using JSON files.
4. To maintain basic security such as failed attempt tracking and account locking.
5. To allow new users to create accounts and manage their basic profile.

---

## 🧩 Key Features
### 🔐 1. Secure Login System
- Users login with:
  - **10-digit Account Number**
  - **4-digit PIN**
- Wrong PIN attempts are tracked.
- After **3 incorrect attempts**, the account gets locked automatically.

---

### 🆕 2. Create New Account
This feature allows users to create their own account directly inside the ATM system.

During account creation:
- User enters their **full name**
- Sets a **4-digit PIN**
- Enters **initial deposit**
- System generates a **unique 10-digit account number**
- Account is saved permanently in `users.json`

✅ After creation, user is logged in automatically.

---

### 💰 3. Balance Inquiry
- Displays the current available balance of the logged-in user.

---

### 💸 4. Cash Withdrawal
- User enters amount to withdraw.
- System checks:
  - valid numeric input
  - amount > 0
  - sufficient balance
  - withdrawal limit rules
- If valid:
  ✅ Amount is deducted and new balance is saved

---

### 🏦 5. Deposit Money
- User enters amount to deposit.
- Validations:
  - numeric input only
  - amount > 0
- If valid:
  ✅ Amount is added and new balance is saved

---

### 🔁 6. Change PIN
- User must enter:
  - current PIN
  - new PIN
  - confirm PIN
- Validation is applied to ensure PIN is exactly **4 digits**.

---

### ✏️ 7. Change Name
- Allows the user to update the account holder name.
- Requires PIN verification.
- Updated name is saved in `users.json`.

---

### 🧾 8. Mini Statement (Transaction History)
Displays a list/table of last few transactions including:

- Date/Time
- Transaction Type (Deposit / Withdraw)
- Amount
- Balance After Transaction

Transactions are stored in `transactions.json`.

---

## 💾 Data Storage (JSON Based)
This project stores data in JSON format for simplicity and permanent saving.

### 📁 `data/users.json`
Stores all user details such as:
- account number
- name
- pin
- balance
- locked status
- failed attempts

### 📁 `data/transactions.json`
Stores all transaction records such as:
- account number
- transaction date
- type
- amount
- remaining balance

---

## 🛠️ Technologies Used
- **Python 3**
- **JSON file handling**
- Console UI formatting

---

## 📂 Project Folder Structure
