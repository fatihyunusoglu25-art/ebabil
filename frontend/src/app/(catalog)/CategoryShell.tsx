import Image from "next/image";
import Link from "next/link";
import { Product } from "@/types";

const FALLBACKS: Record<string, string> = {
  cuzdan: "/cuzdan-fallback.png",
  kartlik: "/kartlik-fallback.png",
  "koltuk-alti-silah-kilifi": "/kilif-fallback.png",
};

export function CategoryShell({ title, products }: { title: string; products: Product[] }) {
  return (
    <div className="mx-auto max-w-6xl px-5 py-12">
      <div className="mb-8 flex items-center justify-between">
        <h1 className="font-display text-3xl">{title}</h1>
        <span className="text-sm text-muted">Zamanı aşan deri parçalar</span>
      </div>
      <div className="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
        {products.map((p) => (
          <Link
            key={p.id}
            href={`/urun/${p.slug}`}
            className="group overflow-hidden rounded-xl border border-border bg-surface shadow-card transition hover:-translate-y-1 hover:shadow-lg"
          >
            <div className="relative aspect-[4/5] bg-border">
              <Image
                src={p.images?.[0]?.url ?? FALLBACKS[p.category] ?? "/story.png"}
                alt={p.name}
                fill
                className="object-cover transition duration-700 group-hover:scale-105"
                sizes="(min-width:1024px) 33vw, 50vw"
              />
            </div>
            <div className="p-4 flex flex-col gap-1">
              <div className="text-sm text-muted uppercase tracking-[0.12em]">{p.category}</div>
              <div className="text-lg">{p.name}</div>
              <div className="text-sm text-muted">₺{p.price.toLocaleString("tr-TR")}</div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
