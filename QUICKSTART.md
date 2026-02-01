# 🚀 Quick Start Guide

## Get Started in 30 Seconds!

### Step 1: Run the Application

```bash
python main.py
```

Or:
```bash
python3 main.py
```

### Step 2: Login with Demo Account

Use one of these test accounts:

| Account Number | PIN  | Balance |
|----------------|------|---------|
| 1234567890     | 1234 | ₹50,000 |
| 9876543210     | 5678 | ₹75,500 |

### Step 3: Try Some Operations!

**Suggested Test Flow:**

1. **Login**
   - Account: `1234567890`
   - PIN: `1234`

2. **Check Balance** (Option 1)
   - See your current balance

3. **Withdraw Money** (Option 2)
   - Try withdrawing ₹5,000
   - Check the validation messages

4. **Deposit Money** (Option 3)
   - Deposit ₹10,000

5. **Check Balance Again** (Option 1)
   - Verify the new balance

6. **View Mini Statement** (Option 5)
   - See your transaction history

7. **Change PIN** (Option 4)
   - Current PIN: `1234`
   - New PIN: `9999`
   - Confirm: `9999`

8. **Exit** (Option 6)

---

## 🧪 Test Scenarios

### Scenario 1: Test Withdrawal Limits

Try withdrawing:
- ✅ ₹5,000 (should work)
- ❌ ₹60,000 (exceeds ₹50,000 limit)
- ❌ ₹50,000 (would leave < ₹500 minimum balance)

### Scenario 2: Test Account Lock

1. Login with: `1234567890`
2. Enter wrong PIN: `0000` (1st attempt)
3. Enter wrong PIN: `0000` (2nd attempt)
4. Enter wrong PIN: `0000` (3rd attempt - LOCKED!)
5. Try logging in again → Account locked message

### Scenario 3: Test Input Validation

Try entering:
- Account number: `123` → Error (need 10 digits)
- PIN: `12` → Error (need 4 digits)
- Withdrawal amount: `-500` → Error (no negatives)
- Withdrawal amount: `abc` → Error (not a number)

### Scenario 4: Complete Transaction Flow

```
Login → Balance ₹50,000
↓
Withdraw ₹5,000 → Balance ₹45,000
↓
Deposit ₹15,000 → Balance ₹60,000
↓
Mini Statement → See 2 recent transactions
↓
Exit
```

---

## 📊 Expected Outputs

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

### Successful Withdrawal
```
✅ Withdrawal successful!
💵 Amount Withdrawn: ₹5,000.00
💰 New Balance: ₹45,000.00
```

### Account Locked
```
❌ Account locked due to multiple failed attempts.
```

---

## 🐛 Troubleshooting

**Issue:** "No module named 'atm'"
- **Fix:** Make sure you're in the `atm-machine-simulation` directory

**Issue:** "File not found: data/users.json"
- **Fix:** The data folder should be created automatically. If not, run:
  ```bash
  mkdir data
  ```

**Issue:** Python version error
- **Fix:** Ensure you have Python 3.7 or higher:
  ```bash
  python --version
  ```

---

## 📝 Notes

- After 3 failed login attempts, the account gets locked
- Minimum balance of ₹500 must be maintained
- Maximum withdrawal per transaction: ₹50,000
- All transactions are logged with timestamps
- PIN changes require current PIN verification

---

**Ready to test? Run `python main.py` now! 🎉**
