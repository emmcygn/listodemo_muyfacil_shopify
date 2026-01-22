import React from "react";
import { ProductCard } from "./ProductCard";

interface ProductGridProps {
  products: any[];
  onAddToCart: (variantId: string) => void;
}

export function ProductGrid({ products, onAddToCart }: ProductGridProps) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      {products.map((product) => (
        <ProductCard 
          key={product.id || product.product_id} 
          product={product} 
          onAdd={onAddToCart} 
        />
      ))}
    </div>
  );
}