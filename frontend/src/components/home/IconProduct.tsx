import Link from "next/link";
import Image from "next/image";
import { Product } from "@/types";

type Props = {
  product?: Product | null;
};

export function IconProduct({ product }: Props) {
  if (!product) {
    return null;
  }
  const hero = product.images?.[0]?.url ?? "/hero1.png";
  const detail = product.images?.[1]?.url ?? "/story.png";
  return (
    <section className="bg-surface px-5 py-12">
      <div className="mx-auto grid max-w-6xl gap-8 rounded-xl border border-border bg-background/60 p-6 shadow-card sm:grid-cols-[1.2fr_1fr]">
        <div className="relative aspect-[4/3] overflow-hidden rounded-lg bg-border">
          <Image src={hero} alt={product.name} fill className="object-cover" sizes="(min-width:1024px) 60vw, 90vw" />
        </div>
        <div className="flex flex-col gap-4">
          <span className="text-xs uppercase tracking-[0.2em] text-muted">İkon Ürün</span>
          <h2 className="font-display text-2xl">{product.name}</h2>
          <p className="text-muted text-sm leading-relaxed">{product.short_story}</p>
          <div className="text-lg">₺{product.price.toLocaleString("tr-TR")}</div>
          <div className="text-sm text-muted">{product.lead_time ?? "Sipariş üzerine hazırlanır · 10–14 gün"}</div>
          <Link
            href={`/urun/${product.slug}`}
            className="inline-flex w-fit items-center justify-center rounded-md bg-foreground text-background px-4 py-2 text-sm tracking-wide transition hover:bg-foreground/80"
          >
            Ürüne Git
          </Link>
          <div className="grid grid-cols-2 gap-3 pt-2">
            <div className="relative h-24 overflow-hidden rounded-md bg-border">
              <Image src={detail} alt="Detay" fill className="object-cover" sizes="200px" />
            </div>
            <div className="relative h-24 overflow-hidden rounded-md bg-border">
              <Image src="/hero3.png" alt="Atölye" fill className="object-cover" sizes="200px" />
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
