import { useState } from "react";
import { Button } from "@openai/apps-sdk-ui/components/Button";
import { useToolOutput } from "./hooks/useToolOutput";

/**
 * OpenAI App SDK globals
 */
declare global {
  interface Window {
    openai?: {
      callTool: (toolName: string, params: any) => Promise<any>;
      setWidgetState: (state: any) => void;
      sendFollowUpMessage?: (params: { prompt: string }) => Promise<void>;
      toolOutput?: any; // FastMCP Cloud injects tool results here
    };
  }
}

/**
 * App - Renders immediately from toolOutput (FastMCP Cloud)
 * The UI-mounting tool must be the FINAL tool call in a discovery turn
 */
export function App() {
  const toolOutput = useToolOutput();
  const [cart, setCart] = useState<any | null>(null);
  const [error, setError] = useState<string | null>(null);

  // Debug: Show loading state if no data yet
  if (!toolOutput?.products) {
    return (
      <div className="p-4 text-gray-500">
        <p>Loading products...</p>
        <p className="text-xs mt-2">
          Debug: toolOutput = {JSON.stringify(toolOutput)}
        </p>
      </div>
    );
  }

  async function handleAddToCart(variantId: string) {
    const result = await window.openai?.callTool(
      cart ? "add_to_cart" : "create_cart",
      cart
        ? { cart_id: cart.cart_id, variant_id: variantId, quantity: 1 }
        : { variant_id: variantId, quantity: 1 }
    );

    if (result) {
      setCart(result);
      window.openai?.setWidgetState({ cart: result });
    }
  }

  function handleViewMore(productTitle: string) {
    window.openai?.sendFollowUpMessage?.({
      prompt: `Show me details for ${productTitle}`,
    });
  }

  function handleCheckout() {
    if (cart?.checkout_url) {
      window.open(cart.checkout_url, "_blank");
    }
  }

  return (
    <div className="space-y-4 p-4">
      {toolOutput.products.map((product: any) => {
        const variant = product.variants?.[0];

        return (
          <div key={product.id} className="border rounded-lg p-3">
            {product.featuredImage?.url && (
              <img
                src={product.featuredImage.url}
                alt={product.featuredImage.altText || product.title}
                className="w-full rounded mb-3"
                style={{ maxHeight: "200px", objectFit: "cover" }}
              />
            )}

            <h3 className="font-bold text-lg">{product.title}</h3>
            
            <p className="text-gray-600 text-sm">
              {variant?.price?.amount} {variant?.price?.currencyCode}
              {variant?.availableForSale ? " · In stock" : " · Out of stock"}
            </p>

            {product.description && (
              <p className="text-gray-500 text-sm mt-1">
                {product.description.slice(0, 80)}
                {product.description.length > 80 ? "…" : ""}
              </p>
            )}

            <div className="flex gap-2 mt-3">
              <Button
                color="primary"
                disabled={!variant?.availableForSale}
                onClick={() => handleAddToCart(variant?.id)}
              >
                Add to cart
              </Button>

              <Button
                color="secondary"
                onClick={() => handleViewMore(product.title)}
              >
                View more
              </Button>
            </div>
          </div>
        );
      })}

      {cart && (
        <div className="border rounded-lg p-4 bg-gray-50 mt-4">
          <h3 className="font-bold text-lg mb-2">Cart</h3>
          <p className="mb-3">
            Total: {cart.estimatedCost?.totalAmount?.amount} {cart.estimatedCost?.totalAmount?.currencyCode}
          </p>
          <Button color="primary" onClick={handleCheckout}>
            Checkout
          </Button>
        </div>
      )}
    </div>
  );
}
