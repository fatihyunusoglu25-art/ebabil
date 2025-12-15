import { fetchProducts } from "@/lib/api";
import { CategoryShell } from "../(catalog)/CategoryShell";

export default async function Page() {
  const products = await fetchProducts("koltuk-alti-silah-kilifi");
  return <CategoryShell title="Koltuk Altı Silah Kılıfı" products={products} />;
}
