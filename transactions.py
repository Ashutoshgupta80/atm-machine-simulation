"""
Transaction management system
Handles logging and retrieval of all ATM transactions
"""

from typing import List, Dict, Optional
from utils import FileManager, get_current_timestamp, Display


class Transaction:
    """Represents a single transaction"""
    
    VALID_TYPES = ["deposit", "withdraw", "pin_change", "balance_check"]
    
    def __init__(self, account_number: str, transaction_type: str, 
                 amount: float, balance_after: float, timestamp: str = None):
        self.account_number = account_number
        self.transaction_type = transaction_type
        self.amount = amount
        self.balance_after = balance_after
        self.timestamp = timestamp or get_current_timestamp()
    
    def to_dict(self) -> Dict:
        """Convert transaction to dictionary"""
        return {
            "account_number": self.account_number,
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "balance_after": self.balance_after,
            "timestamp": self.timestamp
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Transaction':
        """Create Transaction object from dictionary"""
        return cls(
            account_number=data["account_number"],
            transaction_type=data["transaction_type"],
            amount=data["amount"],
            balance_after=data["balance_after"],
            timestamp=data["timestamp"]
        )


class TransactionManager:
    """Manages all transaction operations"""
    
    def __init__(self):
        self.transactions_data = FileManager.load_transactions()
    
    def log_transaction(self, account_number: str, transaction_type: str, 
                       amount: float, balance_after: float) -> bool:
        """
        Log a new transaction
        Returns True if successful
        """
        if transaction_type not in Transaction.VALID_TYPES:
            return False
        
        transaction = Transaction(
            account_number=account_number,
            transaction_type=transaction_type,
            amount=amount,
            balance_after=balance_after
        )
        
        self.transactions_data["transactions"].append(transaction.to_dict())
        return FileManager.save_transactions(self.transactions_data)
    
    def get_user_transactions(self, account_number: str, limit: int = None) -> List[Transaction]:
        """
        Get transactions for a specific user
        If limit is provided, returns last 'limit' transactions
        """
        user_transactions = [
            Transaction.from_dict(t) 
            for t in self.transactions_data["transactions"]
            if t["account_number"] == account_number
        ]
        
        # Sort by timestamp (newest first)
        user_transactions.sort(key=lambda x: x.timestamp, reverse=True)
        
        if limit:
            return user_transactions[:limit]
        return user_transactions
    
    def display_mini_statement(self, account_number: str, limit: int = 5):
        """Display last N transactions for user"""
        transactions = self.get_user_transactions(account_number, limit)
        
        Display.print_header("MINI STATEMENT")
        
        if not transactions:
            print("\n📭 No transactions found.")
            return
        
        print(f"\n{'Date & Time':<25} {'Type':<15} {'Amount':<15} {'Balance':<15}")
        Display.print_divider()
        
        for txn in transactions:
            date_str = Display.format_datetime(txn.timestamp)
            
            # Format transaction type
            type_display = txn.transaction_type.replace("_", " ").title()
            
            # Format amount
            if txn.transaction_type == "withdraw":
                amount_str = f"-{Display.format_currency(txn.amount)}"
            elif txn.transaction_type == "deposit":
                amount_str = f"+{Display.format_currency(txn.amount)}"
            elif txn.transaction_type == "pin_change":
                amount_str = "N/A"
            else:  # balance_check
                amount_str = "N/A"
            
            balance_str = Display.format_currency(txn.balance_after)
            
            print(f"{date_str:<25} {type_display:<15} {amount_str:<15} {balance_str:<15}")
        
        Display.print_divider()
        print(f"\n📊 Showing last {len(transactions)} transaction(s)")
    
    def get_transaction_count(self, account_number: str) -> int:
        """Get total number of transactions for a user"""
        return sum(
            1 for t in self.transactions_data["transactions"]
            if t["account_number"] == account_number
        )
