"""
ATM class - Core business logic
Handles all ATM operations: withdraw, deposit, balance inquiry, PIN change, etc.
"""

from user import User, UserManager
from transactions import TransactionManager
from utils import Display, Validator, get_current_timestamp, pause, FileManager


class ATM:
    """Main ATM machine class"""
    
    WITHDRAWAL_LIMIT = 50000  # Maximum single withdrawal
    MINIMUM_BALANCE = 500  # Minimum balance to maintain
    
    def __init__(self):
        self.user_manager = UserManager()
        self.transaction_manager = TransactionManager()
        self.current_user: User = None
        self.is_running = True
    
    def start(self):
        """Start the ATM system"""
        Display.clear_screen()
        Display.print_header("WELCOME TO XYZ BANK ATM")
        print("\n🏦 Your trusted banking partner")
        
        # Show initial menu: Login or Create Account
        if self.initial_menu():
            self.main_menu()
        else:
            print("\n❌ Exiting...")
    
    def initial_menu(self) -> bool:
        """
        Show initial menu: Login or Create New Account
        Returns True if user successfully logs in or creates account
        """
        while True:
            Display.clear_screen()
            Display.print_header("WELCOME TO XYZ BANK ATM")
            
            print("\n🏦 Please select an option:")
            Display.print_divider()
            print("\n1️⃣  Login to Existing Account")
            print("2️⃣  Create New Account")
            print("3️⃣  Exit")
            Display.print_divider()
            
            choice = input("\n🎯 Select an option (1-3): ").strip()
            
            if choice == "1":
                if self.login():
                    return True
                else:
                    print("\n❌ Login failed.")
                    pause()
            elif choice == "2":
                if self.create_new_account():
                    return True
                else:
                    print("\n❌ Account creation cancelled.")
                    pause()
            elif choice == "3":
                print("\n👋 Thank you for visiting XYZ Bank ATM!")
                return False
            else:
                print("\n❌ Invalid option. Please select 1-3.")
                pause()
    
    def create_new_account(self) -> bool:
        """
        Create a new bank account
        Returns True if account created successfully
        """
        Display.clear_screen()
        Display.print_header("CREATE NEW ACCOUNT")
        
        print("\n🆕 Let's create your new bank account!")
        Display.print_divider()
        
        # Get user's name
        name = input("\n👤 Enter your full name: ").strip()
        if not name or len(name) < 2:
            print("❌ Please enter a valid name (at least 2 characters)")
            pause()
            return False
        
        # Generate account number (10 digits)
        import random
        while True:
            account_number = str(random.randint(1000000000, 9999999999))
            # Check if account already exists
            if not self.user_manager.find_user(account_number):
                break
        
        print(f"\n✅ Your new account number: {account_number}")
        print("⚠️  Please save this number safely!")
        
        # Get initial deposit
        print("\n💰 Initial Deposit (Minimum ₹500):")
        initial_deposit_str = Display.get_input("Enter amount to deposit", "amount")
        if not initial_deposit_str:
            print("❌ Invalid amount")
            pause()
            return False
        
        initial_deposit = float(initial_deposit_str)
        if initial_deposit < 500:
            print("❌ Minimum initial deposit is ₹500")
            pause()
            return False
        
        # Set PIN (No password needed, just set a new PIN)
        print("\n🔐 Set Your 4-Digit PIN:")
        pin = Display.get_input("Create PIN (4 digits)", "pin")
        if not pin:
            print("❌ Invalid PIN format")
            pause()
            return False
        
        # Confirm PIN
        confirm_pin = Display.get_input("Confirm PIN (4 digits)", "pin")
        if not confirm_pin or pin != confirm_pin:
            print("❌ PINs do not match!")
            pause()
            return False
        
        # Create new user
        new_user = User(
            account_number=account_number,
            name=name,
            pin=pin,
            balance=initial_deposit,
            is_locked=False,
            failed_attempts=0,
            created_at=get_current_timestamp()
        )
        
        # Add to users data
        self.user_manager.users_data["users"].append(new_user.to_dict())
        
        # Update user index
        self.user_manager.user_index[account_number] = len(self.user_manager.users_data["users"]) - 1
        
        # Save to file
        if FileManager.save_users(self.user_manager.users_data):
            # Log initial deposit transaction
            self.transaction_manager.log_transaction(
                account_number=account_number,
                transaction_type="deposit",
                amount=initial_deposit,
                balance_after=initial_deposit
            )
            
            Display.clear_screen()
            Display.print_header("ACCOUNT CREATED SUCCESSFULLY")
            print(f"\n✅ Congratulations, {name}!")
            print(f"💳 Account Number: {account_number}")
            print(f"💰 Initial Balance: {Display.format_currency(initial_deposit)}")
            print("\n🔐 Please remember your PIN for future logins.")
            pause()
            
            # Auto-login with new account
            self.current_user = new_user
            return True
        else:
            print("\n❌ Error creating account. Please try again.")
            pause()
            return False

    
    def login(self) -> bool:
        """
        Handle user login with authentication
        Returns True if login successful
        """
        Display.clear_screen()
        Display.print_header("USER LOGIN")
        
        print("\n📝 Please enter your credentials")
        
        # Get account number
        account_number = Display.get_input("Account Number (10 digits)", "account")
        if not account_number:
            return False
        
        # Get PIN
        pin = Display.get_input("PIN (4 digits)", "pin")
        if not pin:
            return False
        
        # Authenticate
        success, user, message = self.user_manager.authenticate(account_number, pin)
        
        if success:
            self.current_user = user
            print(f"\n✅ {message}")
            print(f"👤 Welcome, {self.current_user.name}!")
            pause()
            return True
        else:
            print(f"\n❌ {message}")
            pause()
            return False
    
    def main_menu(self):
        """Display main ATM menu and handle user choices"""
        while self.is_running:
            Display.clear_screen()
            Display.print_header("MAIN MENU")
            
            print(f"\n👤 Account Holder: {self.current_user.name}")
            print(f"💳 Account Number: {self.current_user.account_number}")
            Display.print_divider()
            
            print("\n1️⃣  Balance Inquiry")
            print("2️⃣  Cash Withdrawal")
            print("3️⃣  Deposit Money")
            print("4️⃣  Change PIN")
            print("5️⃣  Change Name")
            print("6️⃣  Mini Statement")
            print("7️⃣  Exit")
            
            Display.print_divider()
            
            choice = input("\n🎯 Select an option (1-7): ").strip()
            
            if choice == "1":
                self.balance_inquiry()
            elif choice == "2":
                self.cash_withdrawal()
            elif choice == "3":
                self.deposit_money()
            elif choice == "4":
                self.change_pin()
            elif choice == "5":
                self.change_name()
            elif choice == "6":
                self.mini_statement()
            elif choice == "7":
                self.exit_atm()
            else:
                print("\n❌ Invalid option. Please select 1-7.")
                pause()
    
    def balance_inquiry(self):
        """Display current account balance"""
        Display.clear_screen()
        Display.print_header("BALANCE INQUIRY")
        
        # Reload user data to get latest balance
        self.current_user = self.user_manager.reload_user(self.current_user.account_number)
        
        balance = self.current_user.get_balance()
        
        print(f"\n💰 Current Balance: {Display.format_currency(balance)}")
        
        # Log transaction
        self.transaction_manager.log_transaction(
            account_number=self.current_user.account_number,
            transaction_type="balance_check",
            amount=0,
            balance_after=balance
        )
        
        pause()
    
    def cash_withdrawal(self):
        """Handle cash withdrawal"""
        Display.clear_screen()
        Display.print_header("CASH WITHDRAWAL")
        
        # Reload user data
        self.current_user = self.user_manager.reload_user(self.current_user.account_number)
        current_balance = self.current_user.get_balance()
        
        print(f"\n💰 Available Balance: {Display.format_currency(current_balance)}")
        print(f"📊 Withdrawal Limit: {Display.format_currency(self.WITHDRAWAL_LIMIT)}")
        print(f"⚠️  Minimum Balance: {Display.format_currency(self.MINIMUM_BALANCE)}")
        Display.print_divider()
        
        # Get withdrawal amount
        amount_str = Display.get_input("Enter withdrawal amount", "amount")
        if not amount_str:
            print("\n❌ Invalid amount.")
            pause()
            return
        
        amount = float(amount_str)
        
        # Validation checks
        if amount > self.WITHDRAWAL_LIMIT:
            print(f"\n❌ Withdrawal amount exceeds limit of {Display.format_currency(self.WITHDRAWAL_LIMIT)}")
            pause()
            return
        
        if amount > current_balance:
            print("\n❌ Insufficient balance!")
            pause()
            return
        
        if (current_balance - amount) < self.MINIMUM_BALANCE:
            print(f"\n❌ Cannot withdraw. Minimum balance of {Display.format_currency(self.MINIMUM_BALANCE)} must be maintained.")
            pause()
            return
        
        # Perform withdrawal
        if self.current_user.withdraw(amount):
            self.user_manager.update_user(self.current_user)
            
            # Log transaction
            self.transaction_manager.log_transaction(
                account_number=self.current_user.account_number,
                transaction_type="withdraw",
                amount=amount,
                balance_after=self.current_user.get_balance()
            )
            
            print(f"\n✅ Withdrawal successful!")
            print(f"💵 Amount Withdrawn: {Display.format_currency(amount)}")
            print(f"💰 New Balance: {Display.format_currency(self.current_user.get_balance())}")
        else:
            print("\n❌ Withdrawal failed. Please try again.")
        
        pause()
    
    def deposit_money(self):
        """Handle money deposit"""
        Display.clear_screen()
        Display.print_header("DEPOSIT MONEY")
        
        # Reload user data
        self.current_user = self.user_manager.reload_user(self.current_user.account_number)
        current_balance = self.current_user.get_balance()
        
        print(f"\n💰 Current Balance: {Display.format_currency(current_balance)}")
        Display.print_divider()
        
        # Get deposit amount
        amount_str = Display.get_input("Enter deposit amount", "amount")
        if not amount_str:
            print("\n❌ Invalid amount.")
            pause()
            return
        
        amount = float(amount_str)
        
        # Perform deposit
        if self.current_user.deposit(amount):
            self.user_manager.update_user(self.current_user)
            
            # Log transaction
            self.transaction_manager.log_transaction(
                account_number=self.current_user.account_number,
                transaction_type="deposit",
                amount=amount,
                balance_after=self.current_user.get_balance()
            )
            
            print(f"\n✅ Deposit successful!")
            print(f"💵 Amount Deposited: {Display.format_currency(amount)}")
            print(f"💰 New Balance: {Display.format_currency(self.current_user.get_balance())}")
        else:
            print("\n❌ Deposit failed. Please try again.")
        
        pause()
    
    def change_pin(self):
        """Handle PIN change"""
        Display.clear_screen()
        Display.print_header("CHANGE PIN")
        
        print("\n🔐 Update your ATM PIN")
        Display.print_divider()
        
        # Verify current PIN
        current_pin = Display.get_input("Enter current PIN", "pin")
        if not current_pin:
            print("\n❌ Invalid PIN format.")
            pause()
            return
        
        if not self.current_user.verify_pin(current_pin):
            print("\n❌ Current PIN is incorrect!")
            pause()
            return
        
        # Get new PIN
        new_pin = Display.get_input("Enter new PIN (4 digits)", "pin")
        if not new_pin:
            print("\n❌ Invalid PIN format.")
            pause()
            return
        
        # Confirm new PIN
        confirm_pin = Display.get_input("Confirm new PIN", "pin")
        if not confirm_pin:
            print("\n❌ Invalid PIN format.")
            pause()
            return
        
        if new_pin != confirm_pin:
            print("\n❌ PINs do not match!")
            pause()
            return
        
        if new_pin == current_pin:
            print("\n❌ New PIN cannot be same as current PIN!")
            pause()
            return
        
        # Change PIN
        if self.current_user.change_pin(new_pin):
            self.user_manager.update_user(self.current_user)
            
            # Log transaction
            self.transaction_manager.log_transaction(
                account_number=self.current_user.account_number,
                transaction_type="pin_change",
                amount=0,
                balance_after=self.current_user.get_balance()
            )
            
            print("\n✅ PIN changed successfully!")
            print("🔐 Please remember your new PIN.")
        else:
            print("\n❌ PIN change failed. Please try again.")
        
        pause()
    
    def change_name(self):
        """Handle name change for account holder"""
        Display.clear_screen()
        Display.print_header("CHANGE ACCOUNT NAME")
        
        print(f"\n👤 Current Name: {self.current_user.name}")
        Display.print_divider()
        
        # Verify PIN for security
        verify_pin = Display.get_input("Enter your PIN to confirm", "pin")
        if not verify_pin:
            print("\n❌ Invalid PIN format.")
            pause()
            return
        
        if not self.current_user.verify_pin(verify_pin):
            print("\n❌ Incorrect PIN! Cannot change name.")
            pause()
            return
        
        # Get new name
        new_name = input("\n✏️  Enter your new name: ").strip()
        
        if not new_name or len(new_name) < 2:
            print("\n❌ Please enter a valid name (at least 2 characters)")
            pause()
            return
        
        if new_name.lower() == self.current_user.name.lower():
            print("\n❌ New name is same as current name!")
            pause()
            return
        
        # Confirm name change
        print(f"\n📝 Current Name: {self.current_user.name}")
        print(f"📝 New Name: {new_name}")
        
        confirm = input("\n⚠️  Are you sure you want to change your name? (yes/no): ").strip().lower()
        
        if confirm not in ['yes', 'y']:
            print("\n❌ Name change cancelled.")
            pause()
            return
        
        # Change name
        old_name = self.current_user.name
        self.current_user.name = new_name
        
        if self.user_manager.update_user(self.current_user):
            print(f"\n✅ Name changed successfully!")
            print(f"👤 Old Name: {old_name}")
            print(f"👤 New Name: {new_name}")
        else:
            print("\n❌ Name change failed. Please try again.")
        
        pause()
    
    def mini_statement(self):
        """Display mini statement (last 5 transactions)"""
        Display.clear_screen()
        self.transaction_manager.display_mini_statement(
            self.current_user.account_number, 
            limit=5
        )
        pause()
    
    def exit_atm(self):
        """Exit the ATM system"""
        Display.clear_screen()
        Display.print_header("THANK YOU")
        
        print("\n✅ Transaction completed successfully.")
        print("👋 Thank you for using XYZ Bank ATM!")
        print("🏦 Have a great day!")
        
        self.is_running = False
        print("\n")
