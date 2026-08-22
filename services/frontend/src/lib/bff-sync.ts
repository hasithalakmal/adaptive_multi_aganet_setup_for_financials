/**
 * BFF-internal utility: given a File Manager batch ID, ensures the corresponding
 * supplier + batch exist in the Data Processor DB and returns the DP batch integer ID.
 *
 * This is needed because FM and DP maintain separate supplier/batch tables with
 * independent auto-increment IDs. All DP endpoints (process, results, publish …)
 * must receive the DP-internal batch ID, not the FM one.
 */

const FM = process.env.FILE_MANAGER_URL ?? "http://localhost:8001";
const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

interface Supplier { id: number; supplier_code: string }
interface Batch    { id: number; supplier_batch_id: string; supplier_id: number; country: string }

export async function resolveDPBatchId(fmBatchId: number): Promise<number> {
  // 1. Fetch FM batch
  const fmBatchRes = await fetch(`${FM}/api/v1/supplier-batches/${fmBatchId}`, { cache: "no-store" });
  if (!fmBatchRes.ok) throw new Error("Supplier batch not found in file manager");
  const fmBatch: Batch = await fmBatchRes.json();

  // 2. Fetch FM supplier name
  const fmSuppliers: Supplier[] = await (await fetch(`${FM}/api/v1/suppliers`, { cache: "no-store" })).json();
  const fmSupplier = fmSuppliers.find(s => s.id === fmBatch.supplier_id);
  if (!fmSupplier) throw new Error("Supplier not found in file manager");

  // 3. Find or create supplier in DP
  const dpSuppliers: Supplier[] = await (await fetch(`${DP}/api/v1/suppliers`, { cache: "no-store" })).json();
  let dpSupplier = dpSuppliers.find(s => s.supplier_code === fmSupplier.supplier_code);
  if (!dpSupplier) {
    dpSupplier = await (await fetch(`${DP}/api/v1/suppliers`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ supplier_name: fmSupplier.supplier_code }),
    })).json() as Supplier;
  }

  // 4. Find or create batch in DP (keyed by supplier_batch_id string)
  const dpBatches: Batch[] = await (
    await fetch(`${DP}/api/v1/supplier-batches?supplier_id=${dpSupplier.id}`, { cache: "no-store" })
  ).json();
  let dpBatch = dpBatches.find(b => b.supplier_batch_id === fmBatch.supplier_batch_id);
  if (!dpBatch) {
    const createRes = await fetch(`${DP}/api/v1/supplier-batches`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        supplier_batch_id: fmBatch.supplier_batch_id,
        supplier_id: dpSupplier.id,
        country: fmBatch.country,
      }),
    });
    dpBatch = await createRes.json() as Batch;
  }

  return dpBatch.id;
}
