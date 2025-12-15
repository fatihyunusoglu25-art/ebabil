 "use client";

import { motion, AnimatePresence } from "framer-motion";
import { useEffect, useState } from "react";

const slides = [
  { id: 1, src: "/hero1.png", alt: "Ürün" },
  { id: 2, src: "/hero2.png", alt: "Dikiş detay" },
  { id: 3, src: "/hero3.png", alt: "Atölye eller" },
];

export function Hero() {
  const [index, setIndex] = useState(0);

  useEffect(() => {
    const timer = setInterval(() => setIndex((i) => (i + 1) % slides.length), 7000);
    return () => clearInterval(timer);
  }, []);

  const current = slides[index];

  return (
    <section className="relative min-h-[70vh] overflow-hidden bg-background">
      <AnimatePresence mode="wait">
        <motion.div
          key={current.id}
          className="absolute inset-0"
          initial={{ opacity: 0.0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          transition={{ duration: 1.2, ease: "easeInOut" }}
          style={{
            backgroundImage: `linear-gradient(135deg, rgba(0,0,0,0.65), rgba(0,0,0,0.4)), url(${current.src})`,
            backgroundSize: "cover",
            backgroundPosition: "center",
          }}
        />
      </AnimatePresence>
      <div className="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/leather.png')] opacity-25" />
      <div className="relative mx-auto flex h-full max-w-6xl flex-col items-center justify-center px-5 text-center">
        <motion.h1
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 0.8, y: 0 }}
          transition={{ duration: 1.2, ease: "easeInOut" }}
          className="font-display text-4xl sm:text-5xl tracking-tight text-foreground/80"
        >
          Sessiz olan kalıcıdır.
        </motion.h1>
      </div>
      <div className="absolute bottom-6 left-1/2 flex -translate-x-1/2 gap-3">
        {slides.map((slide, i) => (
          <span
            key={slide.id}
            className={`h-1.5 w-8 rounded-full transition ${i === index ? "bg-foreground/80" : "bg-foreground/30"}`}
          />
        ))}
      </div>
    </section>
  );
}
