"""
Utility functions for ATM system
Handles validation, file I/O, and helper functions
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional


class FileManager:
    """Handles all file operations for JSON data"""
    
    USERS_FILE = "data/users.json"
    TRANSACTIONS_FILE = "data/transactions.json"
    
    @staticmethod
    def ensure_data_directory():
        """Create data directory if it doesn't exist"""
        os.makedirs("data", exist_ok=True)
    
    @staticmethod
    def load_users() -> Dict:
        """Load users from JSON file"""
        try:
            with open(FileManager.USERS_FILE, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {"users": []}
        except json.JSONDecodeError:
            print("Error: Corrupted users file. Creating new one.")
            return {"users": []}
    
    @staticmethod
    def save_users(data: Dict) -> bool:
        """Save users to JSON file"""
        try:
            with open(FileManager.USERS_FILE, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving users: {e}")
            return False
    
    @staticmethod
    def load_transactions() -> Dict:
        """Load transactions from JSON file"""
        try:
            with open(FileManager.TRANSACTIONS_FILE, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {"transactions": []}
        except json.JSONDecodeError:
            print("Error: Corrupted transactions file. Creating new one.")
            return {"transactions": []}
    
    @staticmethod
    def save_transactions(data: Dict) -> bool:
        """Save transactions to JSON file"""
        try:
            with open(FileManager.TRANSACTIONS_FILE, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving transactions: {e}")
            return False


class Validator:
    """Input validation utilities"""
    
    @staticmethod
    def is_valid_account_number(account_number: str) -> bool:
        """Validate account number (10 digits only)"""
        return account_number.isdigit() and len(account_number) == 10
    
    @staticmethod
    def is_valid_pin(pin: str) -> bool:
        """Validate PIN (4 digits only)"""
        return pin.isdigit() and len(pin) == 4
    
    @staticmethod
    def is_valid_amount(amount_str: str) -> tuple[bool, Optional[float]]:
        """
        Validate amount input
        Returns: (is_valid, parsed_amount)
        """
        try:
            amount = float(amount_str)
            if amount <= 0:
                return False, None
            # Round to 2 decimal places
            amount = round(amount, 2)
            return True, amount
        except ValueError:
            return False, None
    
    @staticmethod
    def is_positive_number(value: float) -> bool:
        """Check if number is positive"""
        return value > 0


class Display:
    """Console display utilities"""
    
    @staticmethod
    def clear_screen():
        """Clear console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_header(title: str):
        """Print formatted header"""
        print("\n" + "=" * 50)
        print(f"{title:^50}")
        print("=" * 50)
    
    @staticmethod
    def print_divider():
        """Print divider line"""
        print("-" * 50)
    
    @staticmethod
    def format_currency(amount: float) -> str:
        """Format amount as currency"""
        return f"₹{amount:,.2f}"
    
    @staticmethod
    def format_datetime(dt_string: str) -> str:
        """Format datetime string for display"""
        try:
            dt = datetime.fromisoformat(dt_string)
            return dt.strftime("%d-%b-%Y %I:%M %p")
        except:
            return dt_string
    
    @staticmethod
    def get_input(prompt: str, input_type: str = "string") -> Optional[str]:
        """
        Get validated input from user
        input_type: 'string', 'number', 'account', 'pin', 'amount'
        """
        try:
            value = input(f"\n{prompt}: ").strip()
            
            if not value:
                return None
            
            if input_type == "account":
                if not Validator.is_valid_account_number(value):
                    print("❌ Invalid account number. Must be 10 digits.")
                    return None
            elif input_type == "pin":
                if not Validator.is_valid_pin(value):
                    print("❌ Invalid PIN. Must be 4 digits.")
                    return None
            elif input_type == "amount":
                is_valid, amount = Validator.is_valid_amount(value)
                if not is_valid:
                    print("❌ Invalid amount. Must be a positive number.")
                    return None
                return str(amount)
            
            return value
        except KeyboardInterrupt:
            print("\n\n⚠️  Operation cancelled by user.")
            return None


def get_current_timestamp() -> str:
    """Get current timestamp in ISO format"""
    return datetime.now().isoformat()


def pause():
    """Pause execution until user presses Enter"""
    input("\nPress Enter to continue...")
