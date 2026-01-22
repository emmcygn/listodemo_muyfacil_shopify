import requests
import json
from backend.config import SHOPIFY_STORE_DOMAIN, SHOPIFY_STOREFRONT_TOKEN, SHOPIFY_API_VERSION

def shopify_graphql(query: str, variables: dict = None):
    if not SHOPIFY_STORE_DOMAIN or not SHOPIFY_STOREFRONT_TOKEN:
        raise Exception("Missing Shopify credentials. Please check SHOPIFY_STORE_DOMAIN and SHOPIFY_STOREFRONT_TOKEN environment variables.")
    
    url = f"https://{SHOPIFY_STORE_DOMAIN}/api/{SHOPIFY_API_VERSION}/graphql.json"
    
    try:
        response = requests.post(
            url,
            headers={
                "Content-Type": "application/json",
                "X-Shopify-Storefront-Access-Token": SHOPIFY_STOREFRONT_TOKEN,
            },
            json={
                "query": query,
                "variables": variables or {}
            },
            timeout=10,
        )
        
        response.raise_for_status()  # Raise exception for HTTP errors
        
        data = response.json()
        
        if "errors" in data:
            raise Exception(f"GraphQL Error: {data['errors']}")
        
        if "data" not in data:
            raise Exception("Invalid response format: missing 'data' key")
            
        return data["data"]
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"Shopify API request failed: {str(e)}")
    except json.JSONDecodeError as e:
        raise Exception(f"Invalid JSON response from Shopify: {str(e)}")
