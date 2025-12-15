export function Footer() {
  return (
    <footer className="border-t border-border bg-surface text-sm text-muted">
      <div className="mx-auto flex max-w-6xl flex-col gap-2 px-5 py-6 sm:flex-row sm:items-center sm:justify-between">
        <div>© {new Date().getFullYear()} Ebabil Atelier. Tüm hakları saklıdır.</div>
        <div className="flex gap-4">
          <span>Kargo ve Teslimat</span>
          <span>İade Politikası</span>
          <span>İletişim</span>
        </div>
      </div>
    </footer>
  );
}
