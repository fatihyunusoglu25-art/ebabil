import Image from "next/image";

export default function EbabilPage() {
  return (
    <div className="mx-auto max-w-6xl px-5 py-12 space-y-8">
      <h1 className="font-display text-3xl">Ebabil Atölye</h1>
      <p className="text-muted leading-relaxed max-w-3xl">
        Sessiz lüksün izinde, her parça elde kesilir ve dikilir. Kusurlar değil, hikayeler taşır. Eller, deri, dikiş ve
        aletler — yüz yok.
      </p>
      <div className="grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
        <div className="relative aspect-[3/2] overflow-hidden rounded-xl bg-surface">
          <Image src="/story.png" alt="Deri dokusu" fill className="object-cover" sizes="(min-width:1024px) 60vw, 90vw" />
        </div>
        <div className="space-y-3">
          <div className="relative h-32 overflow-hidden rounded-lg bg-surface">
            <Image src="/hero3.png" alt="Atölye eller" fill className="object-cover" sizes="100vw" />
          </div>
          <div className="relative h-32 overflow-hidden rounded-lg bg-surface">
            <Image src="/hero2.png" alt="Dikiş" fill className="object-cover" sizes="100vw" />
          </div>
        </div>
      </div>
      <div className="grid gap-4 sm:grid-cols-3">
        <div className="h-32 rounded-lg bg-surface flex items-center justify-center text-muted text-sm">Malzeme</div>
        <div className="h-32 rounded-lg bg-surface flex items-center justify-center text-muted text-sm">İşçilik</div>
        <div className="h-32 rounded-lg bg-surface flex items-center justify-center text-muted text-sm">Sessiz Lüks</div>
      </div>
    </div>
  );
}
