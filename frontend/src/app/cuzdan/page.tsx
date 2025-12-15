import { fetchProducts } from "@/lib/api";
import { CategoryShell } from "../(catalog)/CategoryShell";

export default async function Page() {
  const products = await fetchProducts("cuzdan");
  return <CategoryShell title="Cüzdan" products={products} />;
}
