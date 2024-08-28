"""
Main entry point for the currency converter application
"""
from converter import CurrencyConverter
import sys

def main():
    """Main function to run the currency converter"""
    converter = CurrencyConverter()
    
    print("Welcome to Real-Time Currency Converter!")
    print("=" * 50)
    
    # Check if command line arguments are provided
    if len(sys.argv) == 4:
        # Command line mode
        try:
            amount = float(sys.argv[1])
            from_currency = sys.argv[2].upper()
            to_currency = sys.argv[3].upper()
            
            converter.perform_conversion(amount, from_currency, to_currency)
            
        except ValueError:
            print("Invalid command line arguments.")
            print("Usage: python main.py <amount> <from_currency> <to_currency>")
            print("Example: python main.py 100 USD EUR")
    else:
        # Interactive mode
        converter.run_interactive_mode()

if __name__ == "__main__":
    main()