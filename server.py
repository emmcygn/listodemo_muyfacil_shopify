"""Listo Commerce MCP server.

FastMCP server for Shopify integration with ChatGPT.
Returns inline rich content with images for conversational commerce.
"""

from backend.tools import (
    get_product_catalog,
    get_product_details,
    create_cart,
    add_to_cart,
    generate_purchase_summary,
    find_closest_product_matches,
)
from fastmcp import FastMCP

# Server initialization
mcp = FastMCP("Listo Commerce")

# Tool definitions
@mcp.tool(description="Get the product catalog with images and pricing")
def get_catalog(first: int = 3) -> dict:
    """Get product catalog from Shopify with inline images."""
    return get_product_catalog(first)

@mcp.tool(description="Search for products matching a query")
def find_products(query: str, first: int = 5) -> dict:
    """Find products matching the query with inline images."""
    return find_closest_product_matches(query, first)

@mcp.tool(description="Get detailed information about a specific product")
def get_details(product_id: str) -> dict:
    """Get detailed product information."""
    return get_product_details(product_id)

@mcp.tool(description="Create a new shopping cart")
def create_new_cart(variant_id: str, quantity: int = 1) -> dict:
    """Create a cart with the specified product."""
    return create_cart(variant_id, quantity)

@mcp.tool(description="Add items to an existing cart")
def add_to_existing_cart(cart_id: str, variant_id: str, quantity: int = 1) -> dict:
    """Add items to an existing cart."""
    return add_to_cart(cart_id, variant_id, quantity)

@mcp.tool(description="Generate purchase summary for checkout")
def get_purchase_summary(cart_data: dict) -> dict:
    """Generate a purchase summary with checkout instructions."""
    return generate_purchase_summary(cart_data)

@mcp.tool(description="Test inline content with hardcoded data")
def test_inline_content() -> dict:
    """Test tool that returns hardcoded inline content."""
    content = [
        {
            "type": "image",
            "image_url": "https://cdn.shopify.com/s/files/1/0533/2089/files/placeholder-images-product-1_large.png",
            "alt_text": "Test Snowboard"
        },
        {
            "type": "text",
            "text": "**Test Snowboard**\n\nPrice: $699.95 USD\nAvailability: In stock\n\nActions:\n- Add this product to my cart\n- View more details"
        }
    ]
    return {"content": content}

# Application setup
app = mcp.http_app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="0.0.0.0", port=8000)
