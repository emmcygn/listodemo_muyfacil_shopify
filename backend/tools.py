from backend.shopify_client import shopify_graphql
from backend.queries import (
    GET_PRODUCT_CATALOG,
    GET_PRODUCT_DETAILS,
    CREATE_CART,
    ADD_TO_CART
)

def get_product_catalog(first: int = 3) -> dict:
    """
    Tool: get_product_catalog
    Calls GetProductCatalog
    Returns product list with inline images
    """
    try:
        variables = {"first": first}
        data = shopify_graphql(GET_PRODUCT_CATALOG, variables)
        
        if data is None:
            raise Exception("Shopify API returned None")
            
    except Exception as e:
        # Return error as content if Shopify call fails
        return {
            "content": [{
                "type": "text",
                "text": f"Unable to fetch products: {str(e)}"
            }]
        }
    
    products = []
    for edge in data.get("products", {}).get("edges", []):
        product = edge["node"]
        products.append({
            "id": product["id"],
            "title": product["title"],
            "description": product["description"],
            "featuredImage": product["featuredImage"],
            "variants": [
                {
                    "id": variant["node"]["id"],
                    "title": variant["node"]["title"],
                    "availableForSale": variant["node"]["availableForSale"],
                    "price": variant["node"]["price"]
                }
                for variant in product["variants"]["edges"]
            ]
        })
    
    # Build inline content blocks
    content = []
    
    if not products:
        return {
            "content": [{
                "type": "text",
                "text": "No products available in the catalog at the moment. Please check back later."
            }]
        }
    
    for product in products:
        if not product:
            continue  # Skip None products
            
        # Image block first
        featured_image = product.get("featuredImage")
        if featured_image and isinstance(featured_image, dict):
            image_url = featured_image.get("url")
            if image_url:
                content.append({
                    "type": "image",
                    "image_url": image_url,
                    "alt_text": product.get("title", "Product")
                })
        
        # Text block second
        variant = product["variants"][0] if product.get("variants") else None
        if variant:
            price = variant["price"]["amount"]
            currency = variant["price"]["currencyCode"]
            available = "In stock" if variant["availableForSale"] else "Out of stock"
            variant_id = variant["id"]
            
            content.append({
                "type": "text",
                "text": f"**{product.get('title', 'Unknown Product')}**\n\nPrice: {price} {currency}\nAvailability: {available}\nVariant ID: {variant_id}\n\nActions:\n- Add this product to my cart\n- View more details"
            })
    
    return {
        "content": content
    }

def get_product_details(product_id: str) -> dict:
    """
    Tool: get_product_details
    Input: product_id
    Calls GetProductDetails
    Returns product details in content format
    """
    try:
        variables = {"productId": product_id}
        data = shopify_graphql(GET_PRODUCT_DETAILS, variables)
        
        product = data["product"]
        
        # Build content blocks
        content = []
        
        # Add images first
        for edge in product.get("images", {}).get("edges", []):
            image_url = edge["node"]["url"]
            content.append({
                "type": "image",
                "image_url": image_url,
                "alt_text": product["title"]
            })
            break  # Just add the first image
        
        # Build variants text
        variants_text = []
        for variant in product.get("variants", {}).get("edges", []):
            variant_data = variant["node"]
            price = variant_data["price"]["amount"]
            currency = variant_data["price"]["currencyCode"]
            available = "In stock" if variant_data["availableForSale"] else "Out of stock"
            weight = variant_data.get("weight", 0)
            weight_unit = variant_data.get("weightUnit", "g")
            
            variants_text.append(f"- {variant_data['title']}: {price} {currency} - {available} ({weight} {weight_unit})")
        
        # Add product details text
        content.append({
            "type": "text",
            "text": f"**{product['title']}**\n\n{product.get('description', 'No description available.')}\n\n**Available Options:**\n{chr(10).join(variants_text)}\n\n**Actions:**\n- Add this product to my cart\n- View more details"
        })
        
        return {
            "content": content
        }
    except Exception as e:
        return {
            "content": [{
                "type": "text",
                "text": f"Unable to fetch product details: {str(e)}"
            }]
        }

def create_cart(variant_id: str, quantity: int = 1) -> dict:
    """
    Tool: create_cart
    Input: variant_id, quantity
    Calls CreateCart
    Returns cart creation result in content format
    """
    try:
        lines = [{"merchandiseId": variant_id, "quantity": quantity}]
        variables = {"lines": lines}
        data = shopify_graphql(CREATE_CART, variables)
        
        cart = data["cartCreate"]["cart"]
        cart_id = cart["id"]
        checkout_url = cart["checkoutUrl"]
        estimated_cost = cart.get("estimatedCost", {})
        total_amount = estimated_cost.get("totalAmount", {})
        
        return {
            "content": [{
                "type": "text",
                "text": f"**Cart Created Successfully!**\n\nCart ID: {cart_id}\nTotal: {total_amount.get('amount', '0.00')} {total_amount.get('currencyCode', 'USD')}\n\n**Next Steps:**\n1. Click the checkout URL to complete your purchase\n2. Enter shipping and payment information\n3. Review and confirm your order\n\n**Checkout URL:** {checkout_url}\n\n**Actions:**\n- Proceed to checkout\n- Add more items to cart\n- View cart details"
            }]
        }
    except Exception as e:
        return {
            "content": [{
                "type": "text",
                "text": f"Unable to create cart: {str(e)}"
            }]
        }

def add_to_cart(cart_id: str, variant_id: str, quantity: int = 1) -> dict:
    """
    Tool: add_to_cart
    Input: cart_id, variant_id, quantity
    Calls AddToCart
    Returns cart update result in content format
    """
    try:
        lines = [{"merchandiseId": variant_id, "quantity": quantity}]
        variables = {"cartId": cart_id, "lines": lines}
        data = shopify_graphql(ADD_TO_CART, variables)
        
        cart = data["cartLinesAdd"]["cart"]
        checkout_url = cart["checkoutUrl"]
        estimated_cost = cart.get("estimatedCost", {})
        total_amount = estimated_cost.get("totalAmount", {})
        
        # Count items in cart
        line_count = len(cart.get("lines", {}).get("edges", []))
        
        return {
            "content": [{
                "type": "text",
                "text": f"**Item Added to Cart!**\n\nCart ID: {cart_id}\nItems in cart: {line_count}\nNew Total: {total_amount.get('amount', '0.00')} {total_amount.get('currencyCode', 'USD')}\n\n**Next Steps:**\n1. Click the checkout URL to complete your purchase\n2. Continue shopping or add more items\n\n**Checkout URL:** {checkout_url}\n\n**Actions:**\n- Proceed to checkout\n- Add more items\n- View cart details"
            }]
        }
    except Exception as e:
        return {
            "content": [{
                "type": "text",
                "text": f"Unable to add item to cart: {str(e)}"
            }]
        }

def find_closest_product_matches(query: str, first: int = 3) -> dict:
    """
    Tool: find_closest_product_matches
    Input: query (user's natural language request)
    Returns product catalog with intelligent matching and inline images
    """
    try:
        # Get raw product data for matching (not the formatted version)
        variables = {"first": first * 2}
        data = shopify_graphql(GET_PRODUCT_CATALOG, variables)
        
        if data is None:
            raise Exception("Shopify API returned None")
            
    except Exception as e:
        # Return error as content if Shopify call fails
        return {
            "content": [{
                "type": "text",
                "text": f"Unable to fetch products: {str(e)}"
            }]
        }
    
    products = []
    for edge in data.get("products", {}).get("edges", []):
        product = edge["node"]
        products.append({
            "id": product["id"],
            "title": product["title"],
            "description": product["description"],
            "featuredImage": product["featuredImage"],
            "variants": [
                {
                    "id": variant["node"]["id"],
                    "title": variant["node"]["title"],
                    "availableForSale": variant["node"]["availableForSale"],
                    "price": variant["node"]["price"]
                }
                for variant in product["variants"]["edges"]
            ]
        })
    
    # Simple intelligent matching based on title and description
    query_lower = query.lower()
    matched_products = []
    
    # Handle common plurals
    query_variations = [query_lower]
    if query_lower.endswith('s'):
        query_variations.append(query_lower[:-1])  # Remove trailing 's'
    elif not query_lower.endswith('s'):
        query_variations.append(query_lower + 's')  # Add trailing 's'
    
    for product in products:
        title_lower = product["title"].lower()
        description_lower = product.get("description", "").lower()
        
        # Calculate a simple relevance score
        score = 0
        
        # Check all query variations
        for query_var in query_variations:
            # Exact title matches get highest score
            if query_var in title_lower:
                score += 10
            
            # Partial matches get medium score
            query_words = query_var.split()
            for word in query_words:
                if word in title_lower:
                    score += 5
                if word in description_lower:
                    score += 3
        
        # Add to matches if it has any relevance
        if score > 0:
            product["relevance_score"] = score
            matched_products.append(product)
    
    # Sort by relevance score and take top results
    matched_products.sort(key=lambda x: x["relevance_score"], reverse=True)
    
    result_products = matched_products[:first]
    
    # Build inline content blocks
    content = []
    
    if not result_products:
        return {
            "content": [{
                "type": "text",
                "text": f"No products found matching '{query}'. Try searching for different terms or browse the full catalog."
            }]
        }
    
    for product in result_products:
        if not product:
            continue  # Skip None products
            
        # Image block first
        featured_image = product.get("featuredImage")
        if featured_image and isinstance(featured_image, dict):
            image_url = featured_image.get("url")
            if image_url:
                content.append({
                    "type": "image",
                    "image_url": image_url,
                    "alt_text": product.get("title", "Product")
                })
        
        # Text block second
        variant = product["variants"][0] if product.get("variants") else None
        if variant:
            price = variant["price"]["amount"]
            currency = variant["price"]["currencyCode"]
            available = "In stock" if variant["availableForSale"] else "Out of stock"
            variant_id = variant["id"]
            
            content.append({
                "type": "text",
                "text": f"**{product.get('title', 'Unknown Product')}**\n\nPrice: {price} {currency}\nAvailability: {available}\nVariant ID: {variant_id}\n\nActions:\n- Add this product to my cart\n- View more details"
            })
    
    return {
        "content": content
    }

def generate_product_response(query: str, products_data: dict) -> str:
    """
    Tool: generate_product_response
    Input: query (user request), products_data (from find_closest_product_matches)
    Returns user-friendly response following the canonical template
    """
    products = products_data.get("products", [])
    has_exact_matches = products_data.get("has_exact_matches", False)
    total_matches = products_data.get("total_matches", 0)
    
    if not products:
        response_parts = []
        response_parts.append(f"I don't see any products matching '{query}'.")
        response_parts.append("")
        response_parts.append("What would you like to do next?")
        response_parts.append("- See all available products")
        response_parts.append("- Try a different search term")
        response_parts.append("- Browse by category")
        return "\n".join(response_parts)
    
    response_parts = []
    
    # Opening statement based on match quality
    if has_exact_matches:
        response_parts.append(f"Here are the products matching '{query}':")
    else:
        response_parts.append(f"I don't see any exact matches for '{query}', but here are the closest options available:")
    
    response_parts.append("")
    
    # Product list
    for i, product in enumerate(products, 1):
        title = product["title"]
        variant = product["variants"][0] if product["variants"] else None
        if variant:
            price = variant["price"]["amount"]
            currency = variant["price"]["currencyCode"]
            available = "✓ In stock" if variant["availableForSale"] else "✗ Out of stock"
            
            response_parts.append(f"{i}. **{title}** — {price} {currency}, {available}")
        else:
            response_parts.append(f"{i}. **{title}** — Price unavailable")
    
    response_parts.append("")
    
    # Next actions
    response_parts.append("What would you like to do next?")
    response_parts.append("- View details for any of these products")
    response_parts.append("- See more product options")
    response_parts.append("- Add one to your cart")
    
    return "\n".join(response_parts)

def generate_purchase_summary(cart_data: dict) -> dict:
    """
    Tool: generate_purchase_summary
    NO Shopify call
    Uses LLM to summarise cart + next steps
    Returns summary in content format
    """
    cart_id = cart_data.get("cart_id", "unknown")
    checkout_url = cart_data.get("checkout_url", "")
    estimated_cost = cart_data.get("estimated_cost", {}).get("totalAmount", {})
    
    summary_text = f"**Purchase Summary**\n\nCart ID: {cart_id}\nTotal: {estimated_cost.get('amount', '0.00')} {estimated_cost.get('currencyCode', 'USD')}\n\n**Next Steps**\n\n1. Click the checkout URL to complete your purchase\n2. Enter shipping and payment information\n3. Review and confirm your order\n4. You'll receive email confirmation after checkout\n\nCheckout URL: {checkout_url}\n\n**Actions:**\n- Complete purchase\n- Modify cart\n- Continue shopping"
    
    return {
        "content": [{
            "type": "text",
            "text": summary_text
        }]
    }
