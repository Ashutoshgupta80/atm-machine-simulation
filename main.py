"""
ATM Machine Simulation - Main Entry Point
A console-based ATM system with authentication, transactions, and logging

Author: Python Developer
Project: ATM Machine Simulation
"""

from atm import ATM
from utils import FileManager


def main():
    """Main function to start the ATM application"""
    # Ensure data directory exists
    FileManager.ensure_data_directory()
    
    # Initialize and start ATM
    atm = ATM()
    atm.start()


if __name__ == "__main__":
    main()
