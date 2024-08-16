"""
Configuration file for currency converter
Contains API settings and constants
"""

# API Configuration
API_BASE_URL = "https://api.exchangerate-api.com/v4/latest/"
FALLBACK_API_URL = "https://api.exchangerate.host/latest"

# Supported currencies (can be expanded)
SUPPORTED_CURRENCIES = {
    'USD': 'US Dollar',
    'EUR': 'Euro',
    'GBP': 'British Pound',
    'JPY': 'Japanese Yen',
    'CAD': 'Canadian Dollar',
    'AUD': 'Australian Dollar',
    'CHF': 'Swiss Franc',
    'CNY': 'Chinese Yuan',
    'INR': 'Indian Rupee',
    'BRL': 'Brazilian Real',
    'RUB': 'Russian Ruble',
    'MXN': 'Mexican Peso',
    'KRW': 'South Korean Won',
    'SGD': 'Singapore Dollar'
}

# Request settings
REQUEST_TIMEOUT = 10
CACHE_DURATION = 300  # 5 minutes in seconds