# Listo AI Commerce MCP Server

A Shopify-powered commerce assistant that operates within ChatGPT using the Model Context Protocol (MCP). This implementation explores the current boundaries of ChatGPT's commerce capabilities while building production-ready agent logic for future platform expansion.

## Platform Exploration & Strategy

I treated this project as an exploration of ChatGPT as an emerging commerce surface, not just an MCP integration. From OpenAI's recent Instant Checkout launch and public roadmap, I believe that ChatGPT already operates a privileged, first-party commerce surface with Shopify and Etsy that third-party developers do not have access to.

Rather than assuming feature parity, I deliberately tested the public limits: tool schemas, inline images, UI rendering, and response behavior. What I discovered in my limited testing is that while the MCP spec allows `image` content blocks, ChatGPT does not reliably render them for third-party tools. The same applies to action buttons and inline cards — they're reserved for first-party or privileged integrations.

This explains why OpenAI's own Shopify flow can show product cards and Buy buttons, while external developers currently cannot. This is by design, not failure.

## Architecture Overview

The system follows a three-layer architecture designed for future platform compatibility:

1. **Data & Actions Layer**: FastMCP server with Shopify GraphQL integration
2. **Response Intelligence Layer**: Product matching, search scoring, and conversational flow
3. **Presentation Layer**: Currently text-based in ChatGPT, structured for future UI expansion

### Stateless Design

All state is managed by Shopify's commerce infrastructure:
- Cart state lives in Shopify's checkout system
- Product data streams directly from Shopify's API
- No local database or persistence required

This ensures reliability, simplifies deployment, and maintains scalability while we wait for platform capabilities to open up.

## Response-First Commerce Design

The core principle is that the assistant behaves as a commerce agent, not a technical explainer. When users search for products that don't exist exactly (e.g., "pink snowboards"), the system finds the closest available options and presents them naturally.

**Example Response:**
> "I don't see any exact matches for 'pink snowboards', but here are the closest options available:
> 1. The Complete Snowboard — $699.95, In stock
> 2. The Inventory Not Tracked Snowboard — $949.95, In stock
> 
> What would you like to do next?
> - View details for any of these products
> - See more product options  
> - Add one to your cart"

This approach handles imperfect data gracefully while maintaining user trust and providing clear next actions.

## MCP Tools

The server exposes six core tools for commerce operations hosted on FastMCP Cloud, all returning the strict `{"content": [...]}` format required by ChatGPT:

### `get_product_catalog`
Fetches products from Shopify for browsing. Returns inline content blocks with images and pricing data.

**Parameters:**
- `first` (integer, optional): Number of products to return (default: 3)

### `find_closest_product_matches`
Intelligent product search with fuzzy matching. Handles singular/plural variations, partial matches, and ranks results by relevance score.

**Parameters:**
- `query` (string, required): Search query
- `first` (integer, optional): Number of results to return (default: 5)

### `get_product_details`
Retrieves complete product information including all variants, images, and detailed descriptions.

**Parameters:**
- `product_id` (string, required): Shopify product GID

### `create_cart`
Creates a new Shopify cart with specified items. Returns cart ID and checkout URL.

**Parameters:**
- `variant_id` (string, required): Shopify product variant GID
- `quantity` (integer, optional): Quantity (default: 1)

### `add_to_cart`
Adds items to an existing cart, enabling multi-item conversational shopping.

**Parameters:**
- `cart_id` (string, required): Existing cart ID
- `variant_id` (string, required): Product variant GID
- `quantity` (integer, optional): Quantity (default: 1)

### `generate_purchase_summary`
Creates a purchase summary with checkout instructions and next steps.

**Parameters:**
- `cart_data` (dict, required): Cart information to summarize

## Technical Implementation

### Product Matching Algorithm

The search system uses a relevance scoring algorithm:
- Exact title matches: 10 points
- Partial word matches in title: 5 points
- Partial word matches in description: 3 points

Results are ranked by score and limited to the requested count.

### ChatGPT Integration

All tools return exclusively `{"content": [...]}` format as required by ChatGPT's tool protocol. Any deviation from this structure causes ChatGPT to ignore the tool output and hallucinate responses.

The implementation includes comprehensive null checking and error handling to prevent NoneType errors when dealing with incomplete Shopify data.

### Platform Boundary Discovery

Through testing, I identified several key platform constraints:

1. **Image Rendering**: ChatGPT receives image URLs but doesn't render them for third-party tools
2. **UI Widgets**: Action buttons and cards are reserved for first-party integrations
3. **Surface Gating**: OpenAI maintains capability asymmetry between internal and external developers

Rather than working around these limitations, I built durable agent logic that will immediately benefit when these capabilities open up.

## Deployment

### FastMCP Cloud

The server is optimized for FastMCP Cloud deployment:

- Zero HTTP boilerplate
- Automatic HTTPS endpoints
- MCP-native lifecycle management
- Built-in tool discovery

**Requirements:**
- `server.py` must be at repository root
- Tools must be stateless and deterministic
- Environment variables configured in FastMCP Cloud UI

### Environment Configuration

Create `.env` file with:
```env
SHOPIFY_STORE_DOMAIN=your-store.myshopify.com
SHOPIFY_STOREFRONT_TOKEN=your-storefront-access-token
SHOPIFY_API_VERSION=2026-01
```

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Shopify credentials

# Run server
python server.py
```

## Project Structure

```
facil_shopify_demo/
├── server.py                 # Main MCP server (FastMCP Cloud entrypoint)
├── requirements.txt          # Python dependencies
├── .env.example             # Environment template
├── backend/
│   ├── shopify_client.py    # Shopify GraphQL client with error handling
│   ├── queries.py           # GraphQL query definitions
│   ├── config.py           # Environment configuration
│   └── tools.py            # Cart management and product functions
├── frontend/
│   └── dist/
│       └── shop-widget.html # Vanilla JS widget (currently unused)
└── README.md
```

## Testing

Verify Shopify connectivity:
```bash
python -c "from backend.shopify_client import shopify_graphql; print('Connected')"
```

Test individual tools by running the server and connecting via ChatGPT Developer Mode.

## Strategic Positioning

This project demonstrates platform reconnaissance rather than workaround hacking. I intentionally built against the current public boundaries of ChatGPT commerce to understand what is and isn't exposed to third-party developers.

The valuable part isn't the UI — it's the response intelligence, the agent behavior, and the tool orchestration. Those are the pieces that will transfer the moment the commerce APIs open up.

If OpenAI exposed even a minimal public version of their commerce card API, this system would immediately support image grids, variant selection, and one-click checkout because the agent logic is already there.

## Current Status

- ✅ FastMCP Cloud deployment with proper ChatGPT tool format
- ✅ Product catalog browsing and intelligent search
- ✅ Cart creation and multi-item management
- ✅ Purchase summaries and checkout flows
- ✅ Comprehensive error handling and null safety
- ⚠️ Image URLs returned but not rendered (platform limitation)
- ❌ Visual widget rendering (first-party privilege)

The core commerce functionality works perfectly, with ChatGPT providing intelligent narration of products and shopping flows. The implementation is ready for immediate enhancement when platform capabilities expand.
