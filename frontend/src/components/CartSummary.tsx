import React from "react";
import { ButtonLink } from "@openai/apps-sdk-ui/components/Button";
import { Badge } from "@openai/apps-sdk-ui/components/Badge";

interface CartSummaryProps {
  cart: any;
  onCheckout: () => void;
}

export function CartSummary({ cart, onCheckout }: CartSummaryProps) {
  const totalAmount = cart.estimatedCost?.totalAmount?.amount || cart.total_price?.amount || "0";
  const currency = cart.estimatedCost?.totalAmount?.currencyCode || cart.total_price?.currencyCode || "USD";
  const checkoutUrl = cart.checkout_url || cart.checkoutUrl;

  return (
    <div className="border border-gray-200 rounded-lg p-6 bg-gray-50">
      <div className="space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="text-xl font-bold">Your Cart</h2>
          <Badge color="success" variant="solid">
            Ready to checkout
          </Badge>
        </div>

        <div className="border-t border-gray-200 pt-4">
          <div className="flex justify-between items-center mb-4">
            <span className="text-lg font-semibold">Total:</span>
            <span className="text-2xl font-bold text-green-600">
              {totalAmount} {currency}
            </span>
          </div>

          {checkoutUrl ? (
            <ButtonLink
              href={checkoutUrl}
              target="_blank"
              size="lg"
              color="secondary"
              block
            >
              Complete Checkout
            </ButtonLink>
          ) : (
            <button
              onClick={onCheckout}
              className="w-full bg-blue-600 text-white py-3 px-4 rounded-lg font-semibold hover:bg-blue-700 transition-colors"
            >
              Complete Checkout
            </button>
          )}
        </div>
      </div>
    </div>
  );
}