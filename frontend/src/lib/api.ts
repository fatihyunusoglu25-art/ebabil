import { Availability, CategorySlug, OrderRequest, OrderResponse, PaymentInitResponse, Product } from "@/types";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:8000";

async function handle<T>(res: Response): Promise<T> {
  if (!res.ok) {
    throw new Error(`API error ${res.status}`);
  }
  return (await res.json()) as T;
}

export async function fetchAvailability(): Promise<Availability> {
  const res = await fetch(`${API_BASE}/api/availability`, { next: { revalidate: 60 } });
  return handle<Availability>(res);
}

export async function fetchProducts(category?: CategorySlug, limit = 9): Promise<Product[]> {
  const qs = category ? `?category=${category}` : "";
  const res = await fetch(`${API_BASE}/api/products${qs}`, { next: { revalidate: 60 } });
  const data = await handle<{ items: Product[] }>(res);
  return data.items.slice(0, limit);
}

export async function fetchProduct(slug: string): Promise<Product | null> {
  const res = await fetch(`${API_BASE}/api/products/${slug}`, { cache: "no-store" });
  if (res.status === 404) return null;
  return handle<Product>(res);
}

export async function createOrder(payload: OrderRequest): Promise<OrderResponse> {
  const res = await fetch(`${API_BASE}/api/orders`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return handle<OrderResponse>(res);
}

export async function initPayment(order_id: string, idempotency_key: string): Promise<PaymentInitResponse> {
  const res = await fetch(`${API_BASE}/api/payments/iyzico/init`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ order_id, idempotency_key }),
  });
  return handle<PaymentInitResponse>(res);
}
