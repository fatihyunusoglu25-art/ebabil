import { fetchProducts } from "@/lib/api";
import { CategoryShell } from "../(catalog)/CategoryShell";

export default async function Page() {
  const products = await fetchProducts("kartlik");
  return <CategoryShell title="Kartlık" products={products} />;
}
