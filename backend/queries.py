# GraphQL Queries & Mutations for Shopify Storefront API

GET_PRODUCT_CATALOG = """
query GetProductCatalog($first: Int!) {
  products(first: $first) {
    edges {
      node {
        id
        title
        description
        featuredImage {
          url
        }
        variants(first: 10) {
          edges {
            node {
              id
              title
              availableForSale
              price {
                amount
                currencyCode
              }
            }
          }
        }
      }
    }
  }
}
"""

GET_PRODUCT_DETAILS = """
query GetProductDetails($productId: ID!) {
  product(id: $productId) {
    id
    title
    description
    images(first: 5) {
      edges {
        node {
          url
        }
      }
    }
    variants(first: 10) {
      edges {
        node {
          id
          title
          availableForSale
          price {
            amount
            currencyCode
          }
          weight
          weightUnit
        }
      }
    }
  }
}
"""

CREATE_CART = """
mutation CreateCart($lines: [CartLineInput!]!) {
  cartCreate(input: { lines: $lines }) {
    cart {
      id
      checkoutUrl
      estimatedCost {
        totalAmount {
          amount
          currencyCode
        }
      }
    }
    userErrors {
      message
    }
  }
}
"""

ADD_TO_CART = """
mutation AddToCart($cartId: ID!, $lines: [CartLineInput!]!) {
  cartLinesAdd(cartId: $cartId, lines: $lines) {
    cart {
      id
      checkoutUrl
      estimatedCost {
        totalAmount {
          amount
          currencyCode
        }
      }
    }
    userErrors {
      message
    }
  }
}
"""
