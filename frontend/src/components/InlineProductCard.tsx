import React from "react";

type Props = {
  product: any;
  onAddToCart: (variantId: string) => void;
  onViewMore: (productId: string) => void;
};

export function InlineProductCard({
  product,
  onAddToCart,
  onViewMore,
}: Props) {
  const variant = product.variants?.[0];

  return (
    <div
      style={{
        border: "1px solid var(--gray-200)",
        borderRadius: 12,
        padding: 12,
        display: "flex",
        gap: 12,
        maxWidth: 520,
        background: "var(--background-primary)",
      }}
    >
      {/* Image */}
      {product.featuredImage?.url && (
        <img
          src={product.featuredImage.url}
          alt={product.featuredImage.altText || product.title}
          style={{
            width: 96,
            height: 96,
            objectFit: "cover",
            borderRadius: 8,
            flexShrink: 0,
          }}
        />
      )}

      {/* Content */}
      <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 6 }}>
        <strong>{product.title}</strong>

        <span style={{ fontSize: 14, color: "var(--gray-600)" }}>
          {variant?.price?.amount} {variant?.price?.currencyCode}
          {variant?.availableForSale ? " · In stock" : " · Out of stock"}
        </span>

        {product.description && (
          <p style={{ fontSize: 14, color: "var(--gray-700)" }}>
            {product.description.slice(0, 80)}
            {product.description.length > 80 ? "…" : ""}
          </p>
        )}

        {/* Actions */}
        <div style={{ display: "flex", gap: 8, marginTop: 8 }}>
          <button
            disabled={!variant?.availableForSale}
            onClick={() => onAddToCart(variant.id)}
            style={{
              padding: "6px 12px",
              borderRadius: 8,
              border: "none",
              background: "var(--accent-primary)",
              color: "white",
              cursor: "pointer",
            }}
          >
            Add to cart
          </button>

          <button
            onClick={() => onViewMore(product.id)}
            style={{
              padding: "6px 12px",
              borderRadius: 8,
              border: "1px solid var(--gray-300)",
              background: "transparent",
              cursor: "pointer",
            }}
          >
            View more
          </button>
        </div>
      </div>
    </div>
  );
}
