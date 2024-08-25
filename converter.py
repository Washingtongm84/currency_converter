"""
Main currency converter class
Handles user interactions and conversions
"""
from api_client import ExchangeRateAPI
from config import SUPPORTED_CURRENCIES

class CurrencyConverter:
    def __init__(self):
        self.api_client = ExchangeRateAPI()
        self.supported_currencies = SUPPORTED_CURRENCIES
    
    def display_supported_currencies(self):
        """Display all supported currencies"""
        print("\nSupported Currencies:")
        for code, name in self.supported_currencies.items():
            print(f"  {code}: {name}")
    
    def validate_currency(self, currency_code):
        """Check if currency code is supported"""
        return currency_code.upper() in self.supported_currencies
    
    def get_user_input(self):
        """Get conversion details from user"""
        print("\n=== Currency Converter ===")
        
        # Display supported currencies
        self.display_supported_currencies()
        
        # Get amount
        try:
            amount = float(input("\nEnter amount to convert: "))
        except ValueError:
            print("Invalid amount. Please enter a number.")
            return None, None, None
        
        # Get source currency
        from_currency = input("Enter source currency code: ").upper()
        if not self.validate_currency(from_currency):
            print(f"Unsupported currency: {from_currency}")
            return None, None, None
        
        # Get target currency
        to_currency = input("Enter target currency code: ").upper()
        if not self.validate_currency(to_currency):
            print(f"Unsupported currency: {to_currency}")
            return None, None, None
        
        return amount, from_currency, to_currency
    
    def perform_conversion(self, amount, from_currency, to_currency):
        """Perform the currency conversion"""
        print(f"\nConverting {amount} {from_currency} to {to_currency}...")
        
        converted_amount = self.api_client.convert_currency(
            amount, from_currency, to_currency
        )
        
        if converted_amount is not None:
            print(f"✓ {amount:.2f} {from_currency} = {converted_amount:.2f} {to_currency}")
            return converted_amount
        else:
            print("✗ Conversion failed. Please check your inputs or try again later.")
            return None
    
    def run_interactive_mode(self):
        """Run the converter in interactive mode"""
        while True:
            user_input = self.get_user_input()
            
            if user_input[0] is None:
                continue
            
            amount, from_currency, to_currency = user_input
            
            self.perform_conversion(amount, from_currency, to_currency)
            
            # Ask if user wants to continue
            continue_choice = input("\nPerform another conversion? (y/n): ").lower()
            if continue_choice not in ['y', 'yes']:
                print("Thank you for using Currency Converter!")
                break