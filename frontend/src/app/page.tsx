import { fetchAvailability, fetchProducts } from "@/lib/api";
import { Hero } from "@/components/home/Hero";
import { IconProduct } from "@/components/home/IconProduct";
import { AvailabilityBadge } from "@/components/AvailabilityBadge";
import Image from "next/image";

export default async function HomePage() {
  const [availability, products] = await Promise.all([fetchAvailability(), fetchProducts()]);
  const iconProduct = products[0];

  return (
    <div className="bg-background text-foreground">
      <Hero />
      <div className="mx-auto flex max-w-6xl items-center justify-between px-5 py-6">
        <AvailabilityBadge availability={availability} />
        <span className="text-sm text-muted">El yapımı, sınırlı dönem üretimi</span>
      </div>
      <IconProduct product={iconProduct} />
      <div className="mx-auto grid max-w-6xl gap-6 px-5 pb-12 sm:grid-cols-3">
        {[
          { title: "Deri Dokusu", img: "/story.png" },
          { title: "Atölye Eller", img: "/hero3.png" },
          { title: "Sessiz İşçilik", img: "/hero2.png" },
        ].map((item) => (
          <div key={item.title} className="rounded-xl border border-border bg-surface shadow-card">
            <div className="relative aspect-[4/3] overflow-hidden rounded-t-xl bg-border">
              <Image src={item.img} alt={item.title} fill className="object-cover" sizes="(min-width:1024px) 33vw, 90vw" />
            </div>
            <div className="p-4 text-sm text-muted">{item.title}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
