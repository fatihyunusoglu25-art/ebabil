import Link from "next/link";

const NAV = [
  { href: "/cuzdan", label: "Cüzdan" },
  { href: "/kartlik", label: "Kartlık" },
  { href: "/koltuk-alti-silah-kilifi", label: "Koltuk Altı Silah Kılıfı" },
  { href: "/ebabil", label: "Ebabil" },
];

export function Header() {
  return (
    <header className="sticky top-0 z-20 backdrop-blur bg-background/80 border-b border-border">
      <div className="mx-auto flex max-w-6xl items-center justify-between px-5 py-4">
        <Link href="/" className="font-display text-xl tracking-tight">
          EBABİL
        </Link>
        <nav className="flex gap-6 text-sm uppercase tracking-wide">
          {NAV.map((item) => (
            <Link key={item.href} href={item.href} className="hover:text-accent transition-colors">
              {item.label}
            </Link>
          ))}
        </nav>
      </div>
    </header>
  );
}
