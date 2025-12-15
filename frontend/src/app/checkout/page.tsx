import { AvailabilityBadge } from "@/components/AvailabilityBadge";
import { fetchAvailability, fetchProduct, createOrder, initPayment } from "@/lib/api";
import { OrderRequest } from "@/types";
import { redirect } from "next/navigation";

export default async function Checkout({ searchParams }: { searchParams: { product_id?: string; product_slug?: string } }) {
  const availability = await fetchAvailability();
  const productSlug = searchParams.product_slug;
  const product = productSlug ? await fetchProduct(productSlug) : null;
  const productId = searchParams.product_id ?? product?.id;

  async function submitOrder(formData: FormData) {
    "use server";
    const payload: OrderRequest = {
      items: [{ product_id: productId ?? "", quantity: 1 }],
      customer: {
        name: `${formData.get("name") ?? ""}`.trim(),
        phone: `${formData.get("phone") ?? ""}`.trim(),
        email: `${formData.get("email") ?? ""}`.trim(),
        address: `${formData.get("address") ?? ""}`.trim(),
      },
    };
    const order = await createOrder(payload);
    const payment = await initPayment(order.order_id, crypto.randomUUID());
    redirect(payment.redirect_url);
  }

  return (
    <div className="mx-auto max-w-6xl px-5 py-12">
      <div className="mb-6 flex items-center justify-between">
        <h1 className="font-display text-3xl">Ödeme</h1>
        <AvailabilityBadge availability={availability} />
      </div>
      <div className="grid gap-8 lg:grid-cols-[1.2fr_0.8fr]">
        <form action={submitOrder} className="space-y-4 rounded-xl border border-border bg-surface p-6 shadow-card">
          <div className="grid gap-4 sm:grid-cols-2">
            <div>
              <label className="text-sm text-muted">Ad Soyad</label>
              <input name="name" required className="mt-1 w-full rounded-md border border-border bg-background px-3 py-2" />
            </div>
            <div>
              <label className="text-sm text-muted">Telefon</label>
              <input name="phone" required className="mt-1 w-full rounded-md border border-border bg-background px-3 py-2" />
            </div>
          </div>
          <div>
            <label className="text-sm text-muted">E-posta</label>
            <input type="email" name="email" required className="mt-1 w-full rounded-md border border-border bg-background px-3 py-2" />
          </div>
          <div>
            <label className="text-sm text-muted">Adres</label>
            <textarea name="address" required className="mt-1 w-full rounded-md border border-border bg-background px-3 py-2" rows={4} />
          </div>
          <div className="text-sm text-muted">Sipariş üzerine hazırlanır · 10–14 gün</div>
          <button
            type="submit"
            className="inline-flex w-full items-center justify-center rounded-md bg-foreground text-background px-4 py-3 text-sm tracking-wide transition hover:bg-foreground/80 disabled:opacity-60"
            disabled={!availability?.is_open}
          >
            Atölyeden sipariş ver
          </button>
        </form>
        <aside className="space-y-4 rounded-xl border border-border bg-surface p-6 shadow-card">
          <div className="text-sm uppercase tracking-[0.18em] text-muted">Sipariş Özeti</div>
          <div className="flex items-center gap-3">
            <div className="h-16 w-16 rounded-md bg-border" />
            <div>
              <div className="text-foreground">{product?.name ?? "Ürün"}</div>
              <div className="text-sm text-muted">₺{product?.price?.toLocaleString("tr-TR") ?? "—"}</div>
            </div>
          </div>
          <div className="border-t border-border pt-4 text-sm text-muted">
            Üretim Süreci: Sipariş üzerine hazırlanır · 10–14 gün
          </div>
          <div className="flex justify-between text-sm">
            <span>Ara Toplam</span>
            <span>₺{product?.price?.toLocaleString("tr-TR") ?? "—"}</span>
          </div>
          <div className="flex justify-between text-sm">
            <span>Kargo</span>
            <span>0</span>
          </div>
          <div className="flex justify-between text-lg font-semibold">
            <span>Toplam</span>
            <span>₺{product?.price?.toLocaleString("tr-TR") ?? "—"}</span>
          </div>
        </aside>
      </div>
    </div>
  );
}
