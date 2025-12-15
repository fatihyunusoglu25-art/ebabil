export type CategorySlug = "cuzdan" | "kartlik" | "koltuk-alti-silah-kilifi";

export type ProductImage = {
  url: string;
  alt?: string;
  sort_order?: number;
};

export type Product = {
  id: string;
  name: string;
  slug: string;
  price: number;
  lead_time?: string;
  images: ProductImage[];
  short_story?: string;
  leather_type?: string;
  dimensions?: string;
  usage?: string;
  care?: string;
  category: CategorySlug;
};

export type Availability = {
  is_open: boolean;
  message: string;
  period?: {
    id: string;
    starts_at: string;
    ends_at: string;
  } | null;
};

export type OrderRequest = {
  items: { product_id: string; quantity: number }[];
  customer: {
    name: string;
    phone: string;
    email: string;
    address: string;
  };
};

export type OrderResponse = {
  order_id: string;
  order_number: string;
  status: string;
  total: number;
  lead_time: string;
};

export type PaymentInitResponse = {
  payment_id: string;
  checkout_form_content: string;
  redirect_url: string;
};
