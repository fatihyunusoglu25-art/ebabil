import { fetchAvailability, fetchProduct } from "@/lib/api";
import { AvailabilityBadge } from "@/components/AvailabilityBadge";
import Link from "next/link";
import { ProductCarousel } from "@/components/product/ProductCarousel";

type Props = { params: { slug: string } };

export default async function ProductPage({ params }: Props) {
  const [product, availability] = await Promise.all([fetchProduct(params.slug), fetchAvailability()]);
  if (!product) {
    return <div className="mx-auto max-w-4xl px-5 py-16">Ürün bulunamadı.</div>;
  }
  return (
    <div className="mx-auto max-w-6xl px-5 py-12 space-y-10">
      <div className="grid gap-10 lg:grid-cols-[1.1fr_0.9fr]">
        <ProductCarousel images={product.images || []} />
        <div className="space-y-4">
          <AvailabilityBadge availability={availability} />
          <div className="text-sm uppercase tracking-[0.14em] text-muted">{product.category}</div>
          <h1 className="font-display text-3xl">{product.name}</h1>
          <div className="text-2xl">₺{product.price.toLocaleString("tr-TR")}</div>
          <div className="text-sm text-muted">Sipariş üzerine hazırlanır · 10–14 gün</div>
          <Link
            href={`/checkout?product_id=${product.id}&product_slug=${product.slug}`}
            className="inline-flex w-fit items-center justify-center rounded-md bg-foreground text-background px-4 py-3 text-sm tracking-wide transition hover:bg-foreground/80"
          >
            Atölyeden sipariş ver
          </Link>
          <div className="space-y-2 text-sm leading-relaxed text-muted">
            <p>{product.short_story}</p>
            <div>
              <div className="font-semibold text-foreground">Teknik Özellikler</div>
              <ul className="list-disc pl-5 space-y-1">
                {product.leather_type && <li>Deri: {product.leather_type}</li>}
                {product.dimensions && <li>Ölçüler: {product.dimensions}</li>}
                {product.usage && <li>Kullanım: {product.usage}</li>}
                {product.care && <li>Bakım: {product.care}</li>}
              </ul>
            </div>
            <div>
              <div className="font-semibold text-foreground">Atölye Detayı</div>
              <p className="text-sm text-muted">Her parça elde hazırlanır, küçük farklılıklar benzersizliğin kanıtıdır.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
