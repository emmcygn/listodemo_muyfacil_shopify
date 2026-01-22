import React from "react";
import { Button } from "@openai/apps-sdk-ui/components/Button";
import { Badge } from "@openai/apps-sdk-ui/components/Badge";

interface ProductCardProps {
  product: any;
  onAdd: (variantId: string) => void;
}

export function ProductCard({ product, onAdd }: ProductCardProps) {
  const variant = product.variants?.[0];
  if (!variant) return null;

  const price = variant.price?.amount || "0";
  const currency = variant.price?.currencyCode || "USD";
  const imageUrl = product.featuredImage?.url || product.image_url;
  const title = product.title;
  const description = product.description;

  return (
    <div className="border border-gray-200 rounded-lg p-4 space-y-3 hover:shadow-md transition-shadow">
      {imageUrl && (
        <img 
          src={imageUrl} 
          alt={title || "Product"} 
          className="w-full h-48 object-cover rounded-md"
        />
      )}
      
      <div className="space-y-2">
        <h3 className="font-semibold text-lg">{title}</h3>
        {description && (
          <p className="text-sm text-gray-600 line-clamp-2">{description}</p>
        )}
      </div>

      <div className="flex items-center justify-between">
        <div className="font-bold text-lg">
          {price} {currency}
        </div>
        {!variant.availableForSale && (
          <Badge color="secondary" variant="soft">Out of stock</Badge>
        )}
      </div>

      <Button
        onClick={() => onAdd(variant.id)}
        disabled={!variant.availableForSale}
        block
        size="md"
        color="primary"
      >
        {variant.availableForSale ? "Add to cart" : "Unavailable"}
      </Button>
    </div>
  );
}