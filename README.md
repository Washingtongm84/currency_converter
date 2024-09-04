## Real-Time Currency Converter

A Python-based tool for real-time currency conversion using exchange rate APIs.

### Features
- Real-time exchange rates from reliable APIs
- Support for 14 major currencies
- Interactive mode and command-line mode
- Caching to reduce API calls
- Fallback API support
- User-friendly interface

### Installation

1. **Clone or download the files** to your local directory

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Usage

#### Method 1: Interactive Mode (Recommended)
Run the main script without arguments:
```bash
python main.py
```

Follow the on-screen prompts to:
1. Enter the amount to convert
2. Enter source currency code (e.g., USD, EUR, GBP)
3. Enter target currency code
4. View the converted amount

#### Method 2: Command Line Mode
Provide conversion details as command line arguments:
```bash
python main.py <amount> <from_currency> <to_currency>
```

**Examples**:
```bash
python main.py 100 USD EUR
python main.py 50 EUR GBP
python main.py 1000 JPY USD
```

### Supported Currencies
- USD (US Dollar)
- EUR (Euro)
- GBP (British Pound)
- JPY (Japanese Yen)
- CAD (Canadian Dollar)
- AUD (Australian Dollar)
- CHF (Swiss Franc)
- CNY (Chinese Yuan)
- INR (Indian Rupee)
- BRL (Brazilian Real)
- RUB (Russian Ruble)
- MXN (Mexican Peso)
- KRW (South Korean Won)
- SGD (Singapore Dollar)

### File Structure
- `config.py` - Configuration and constants
- `api_client.py` - API communication and caching
- `converter.py` - Main conversion logic and user interface
- `main.py` - Application entry point
- `requirements.txt` - Python dependencies

### Notes
- The tool uses free exchange rate APIs with rate limits
- Exchange rates are cached for 5 minutes to avoid excessive API calls
- If the primary API fails, the tool automatically tries a fallback API
- For production use, consider using paid APIs for more reliability and features

### Error Handling
- Invalid currency codes are detected and reported
- Network errors are handled gracefully
- Invalid numeric inputs are properly validated
- API failures trigger fallback mechanisms