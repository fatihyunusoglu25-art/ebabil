"use client";

import { ProductImage } from "@/types";
import { AnimatePresence, motion } from "framer-motion";
import Image from "next/image";
import { useEffect, useState } from "react";

export function ProductCarousel({ images }: { images: ProductImage[] }) {
  const [index, setIndex] = useState(0);
  const safeImages = images?.length ? images : [];

  useEffect(() => {
    const timer = setInterval(() => {
      setIndex((i) => (i + 1) % Math.max(safeImages.length, 1));
    }, 6000);
    return () => clearInterval(timer);
  }, [safeImages.length]);

  if (!safeImages.length) return null;
  const current = safeImages[index];

  return (
    <div className="space-y-3">
      <div className="relative aspect-[4/5] overflow-hidden rounded-xl bg-surface shadow-card">
        <AnimatePresence mode="wait">
          <motion.div
            key={`${current.url}-${index}`}
            className="absolute inset-0"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 1.0, ease: "easeInOut" }}
          >
            <Image src={current.url} alt={current.alt ?? ""} fill className="object-cover" sizes="(min-width:1024px) 50vw, 90vw" />
          </motion.div>
        </AnimatePresence>
      </div>
      <div className="flex gap-2 overflow-x-auto">
        {safeImages.map((img, i) => (
          <button
            key={img.url + i}
            onClick={() => setIndex(i)}
            className={`relative h-16 w-16 overflow-hidden rounded-md border ${i === index ? "border-foreground" : "border-border"}`}
            aria-label={`Görsel ${i + 1}`}
          >
            <Image src={img.url} alt={img.alt ?? ""} fill className="object-cover" sizes="64px" />
          </button>
        ))}
      </div>
    </div>
  );
}
