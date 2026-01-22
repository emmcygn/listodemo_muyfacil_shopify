export interface Product {
  id: string;
  title: string;
  description: string;
  featuredImage?: {
    url: string;
    altText?: string;
  };
  variants: Variant[];
}

export interface Variant {
  id: string;
  title: string;
  availableForSale: boolean;
  price: {
    amount: string;
    currencyCode: string;
  };
  weight?: number;
  weightUnit?: string;
}

export interface Cart {
  cart_id: string;
  checkout_url: string;
  estimatedCost: {
    totalAmount: {
      amount: string;
      currencyCode: string;
    };
  };
}
