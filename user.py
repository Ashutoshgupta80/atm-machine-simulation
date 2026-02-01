"""
User class for ATM system
Handles user authentication, account operations, and user data management
"""

from typing import Optional, Dict
from utils import FileManager, get_current_timestamp


class User:
    """Represents a bank account user"""
    
    MAX_LOGIN_ATTEMPTS = 3
    
    def __init__(self, account_number: str, name: str, pin: str, 
                 balance: float, is_locked: bool = False, 
                 failed_attempts: int = 0, created_at: str = None):
        self.account_number = account_number
        self.name = name
        self.pin = pin
        self.balance = balance
        self.is_locked = is_locked
        self.failed_attempts = failed_attempts
        self.created_at = created_at or get_current_timestamp()
    
    def to_dict(self) -> Dict:
        """Convert user object to dictionary"""
        return {
            "account_number": self.account_number,
            "name": self.name,
            "pin": self.pin,
            "balance": self.balance,
            "is_locked": self.is_locked,
            "failed_attempts": self.failed_attempts,
            "created_at": self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'User':
        """Create User object from dictionary"""
        return cls(
            account_number=data["account_number"],
            name=data["name"],
            pin=data["pin"],
            balance=data["balance"],
            is_locked=data.get("is_locked", False),
            failed_attempts=data.get("failed_attempts", 0),
            created_at=data.get("created_at")
        )
    
    def verify_pin(self, entered_pin: str) -> bool:
        """Verify if entered PIN matches"""
        return self.pin == entered_pin
    
    def change_pin(self, new_pin: str) -> bool:
        """Change user PIN"""
        self.pin = new_pin
        return True
    
    def withdraw(self, amount: float) -> bool:
        """
        Withdraw money from account
        Returns True if successful, False otherwise
        """
        if amount > self.balance:
            return False
        self.balance -= amount
        self.balance = round(self.balance, 2)
        return True
    
    def deposit(self, amount: float) -> bool:
        """
        Deposit money to account
        Returns True if successful
        """
        self.balance += amount
        self.balance = round(self.balance, 2)
        return True
    
    def get_balance(self) -> float:
        """Get current balance"""
        return self.balance
    
    def lock_account(self):
        """Lock the account"""
        self.is_locked = True
        self.failed_attempts = self.MAX_LOGIN_ATTEMPTS
    
    def unlock_account(self):
        """Unlock the account and reset failed attempts"""
        self.is_locked = False
        self.failed_attempts = 0
    
    def increment_failed_attempts(self):
        """Increment failed login attempts"""
        self.failed_attempts += 1
        if self.failed_attempts >= self.MAX_LOGIN_ATTEMPTS:
            self.lock_account()
    
    def reset_failed_attempts(self):
        """Reset failed attempts counter"""
        self.failed_attempts = 0


class UserManager:
    """Manages user data and operations"""
    
    def __init__(self):
        self.users_data = FileManager.load_users()
        # Create a dictionary for fast lookup: {account_number: user_index}
        self.user_index = {
            user["account_number"]: idx 
            for idx, user in enumerate(self.users_data["users"])
        }
    
    def find_user(self, account_number: str) -> Optional[User]:
        """
        Find user by account number (O(1) lookup)
        Returns User object if found, None otherwise
        """
        if account_number in self.user_index:
            idx = self.user_index[account_number]
            user_data = self.users_data["users"][idx]
            return User.from_dict(user_data)
        return None
    
    def update_user(self, user: User) -> bool:
        """
        Update user data in storage
        Returns True if successful
        """
        if user.account_number in self.user_index:
            idx = self.user_index[user.account_number]
            self.users_data["users"][idx] = user.to_dict()
            return FileManager.save_users(self.users_data)
        return False
    
    def authenticate(self, account_number: str, pin: str) -> tuple[bool, Optional[User], str]:
        """
        Authenticate user with account number and PIN
        Returns: (success, user_object, message)
        """
        user = self.find_user(account_number)
        
        if not user:
            return False, None, "Account not found."
        
        if user.is_locked:
            return False, None, "Account is locked due to multiple failed attempts. Please contact bank."
        
        if user.verify_pin(pin):
            # Successful login - reset failed attempts
            user.reset_failed_attempts()
            self.update_user(user)
            return True, user, "Login successful."
        else:
            # Failed login - increment attempts
            user.increment_failed_attempts()
            self.update_user(user)
            
            remaining = User.MAX_LOGIN_ATTEMPTS - user.failed_attempts
            if user.is_locked:
                return False, None, "Account locked due to multiple failed attempts."
            else:
                return False, None, f"Incorrect PIN. {remaining} attempt(s) remaining."
    
    def reload_user(self, account_number: str) -> Optional[User]:
        """Reload user data from file (to get latest balance/data)"""
        self.users_data = FileManager.load_users()
        self.user_index = {
            user["account_number"]: idx 
            for idx, user in enumerate(self.users_data["users"])
        }
        return self.find_user(account_number)
