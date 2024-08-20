"""
API client for fetching exchange rates
Handles API requests and error management
"""
import requests
import json
import time
from config import API_BASE_URL, FALLBACK_API_URL, REQUEST_TIMEOUT

class ExchangeRateAPI:
    def __init__(self):
        self.cache = {}
        self.cache_timestamp = {}
    
    def get_exchange_rates(self, base_currency='USD'):
        """
        Fetch exchange rates for a base currency
        Uses caching to avoid excessive API calls
        """
        # Check cache first
        current_time = time.time()
        if (base_currency in self.cache and 
            base_currency in self.cache_timestamp and
            current_time - self.cache_timestamp[base_currency] < 300):
            return self.cache[base_currency]
        
        try:
            # Try primary API
            response = requests.get(
                f"{API_BASE_URL}{base_currency}",
                timeout=REQUEST_TIMEOUT
            )
            
            if response.status_code == 200:
                data = response.json()
                rates = data.get('rates', {})
                
                # Cache the results
                self.cache[base_currency] = rates
                self.cache_timestamp[base_currency] = current_time
                
                return rates
            else:
                raise Exception(f"API returned status code: {response.status_code}")
                
        except Exception as e:
            print(f"Primary API failed: {e}. Trying fallback API...")
            
            # Try fallback API
            try:
                response = requests.get(
                    FALLBACK_API_URL,
                    params={'base': base_currency},
                    timeout=REQUEST_TIMEOUT
                )
                
                if response.status_code == 200:
                    data = response.json()
                    rates = data.get('rates', {})
                    
                    # Cache the results
                    self.cache[base_currency] = rates
                    self.cache_timestamp[base_currency] = current_time
                    
                    return rates
                else:
                    raise Exception(f"Fallback API also failed: {response.status_code}")
                    
            except Exception as fallback_error:
                print(f"All APIs failed: {fallback_error}")
                return None
    
    def convert_currency(self, amount, from_currency, to_currency):
        """
        Convert amount from one currency to another
        """
        rates = self.get_exchange_rates(from_currency)
        
        if not rates:
            return None
        
        if to_currency not in rates:
            print(f"Currency {to_currency} not found in exchange rates")
            return None
        
        exchange_rate = rates[to_currency]
        converted_amount = amount * exchange_rate
        
        return converted_amount