"use client";
import { useState, useEffect } from "react";
import { fileManagerApi, Supplier, SupplierBatch } from "@/lib/api/client";
import DataTable from "@/components/tables/DataTable";
import { ColumnDef } from "@tanstack/react-table";

type Tab = "create-supplier" | "create-batch" | "view-batches";

export default function BatchManagerPage() {
  const [tab, setTab] = useState<Tab>("create-supplier");
  const [suppliers, setSuppliers] = useState<Supplier[]>([]);
  const [batches, setBatches] = useState<SupplierBatch[]>([]);
  const [supplierName, setSupplierName] = useState("");
  const [batchId, setBatchId] = useState("");
  const [batchCountry, setBatchCountry] = useState("AUS");
  const [selectedSupplierId, setSelectedSupplierId] = useState<number | "">("");
  const [msg, setMsg] = useState("");

  useEffect(() => {
    fileManagerApi.getSuppliers().then(setSuppliers).catch(() => {});
  }, []);

  async function handleCreateSupplier(e: React.FormEvent) {
    e.preventDefault();
    try {
      await fileManagerApi.createSupplier(supplierName);
      setMsg(`Supplier "${supplierName}" created.`);
      setSupplierName("");
      fileManagerApi.getSuppliers().then(setSuppliers);
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handleCreateBatch(e: React.FormEvent) {
    e.preventDefault();
    if (!selectedSupplierId) return;
    try {
      await fileManagerApi.createBatch({ supplier_batch_id: batchId, supplier_id: Number(selectedSupplierId), country: batchCountry });
      setMsg(`Batch "${batchId}" created.`);
      setBatchId("");
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handleViewBatches() {
    try {
      const data = await fileManagerApi.getBatches(
        selectedSupplierId ? Number(selectedSupplierId) : undefined
      );
      setBatches(data);
      setMsg("");
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  const batchColumns: ColumnDef<SupplierBatch, unknown>[] = [
    { accessorKey: "id", header: "ID" },
    { accessorKey: "supplier_batch_id", header: "Batch ID" },
    { accessorKey: "supplier_id", header: "Supplier ID" },
    { accessorKey: "country", header: "Country" },
    { accessorKey: "created_at", header: "Created At" },
  ];

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-800 mb-4">Batch Manager</h2>

      {/* Tabs */}
      <div className="flex gap-1 border-b mb-6">
        {(["create-supplier", "create-batch", "view-batches"] as Tab[]).map((t) => (
          <button
            key={t}
            onClick={() => { setTab(t); setMsg(""); }}
            className={`px-4 py-2 text-sm font-medium border-b-2 -mb-px transition-colors ${
              tab === t ? "border-blue-600 text-blue-600" : "border-transparent text-gray-500 hover:text-gray-700"
            }`}
          >
            {t === "create-supplier" ? "Create Supplier" : t === "create-batch" ? "Create Batch" : "View Batches"}
          </button>
        ))}
      </div>

      {msg && (
        <div className={`mb-4 px-4 py-2 rounded text-sm ${msg.startsWith("Error") ? "bg-red-50 text-red-700" : "bg-green-50 text-green-700"}`}>
          {msg}
        </div>
      )}

      {tab === "create-supplier" && (
        <form onSubmit={handleCreateSupplier} className="max-w-md space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Supplier Name</label>
            <input
              value={supplierName}
              onChange={(e) => setSupplierName(e.target.value)}
              required
              className="w-full border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="e.g. Acme Corp"
            />
            <p className="text-xs text-gray-400 mt-1">Supplier code will be auto-generated (lowercase, underscored)</p>
          </div>
          <button type="submit" className="px-4 py-2 bg-blue-600 text-white rounded text-sm hover:bg-blue-700">
            Create Supplier
          </button>
        </form>
      )}

      {tab === "create-batch" && (
        <form onSubmit={handleCreateBatch} className="max-w-md space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Supplier</label>
            <select
              value={selectedSupplierId}
              onChange={(e) => setSelectedSupplierId(e.target.value ? Number(e.target.value) : "")}
              required
              className="w-full border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="">Select supplier</option>
              {suppliers.map((s) => (
                <option key={s.id} value={s.id}>{s.supplier_code} (ID: {s.id})</option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Batch ID</label>
            <input
              value={batchId}
              onChange={(e) => setBatchId(e.target.value)}
              required
              className="w-full border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="e.g. BATCH-2024-001"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Country Code</label>
            <input
              value={batchCountry}
              onChange={(e) => setBatchCountry(e.target.value.toUpperCase())}
              required
              maxLength={3}
              className="w-full border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="e.g. AUS"
            />
          </div>
          <button type="submit" className="px-4 py-2 bg-blue-600 text-white rounded text-sm hover:bg-blue-700">
            Create Batch
          </button>
        </form>
      )}

      {tab === "view-batches" && (
        <div className="space-y-4">
          <div className="flex gap-3 items-end">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Filter by Supplier</label>
              <select
                value={selectedSupplierId}
                onChange={(e) => setSelectedSupplierId(e.target.value ? Number(e.target.value) : "")}
                className="border rounded px-3 py-2 text-sm"
              >
                <option value="">All suppliers</option>
                {suppliers.map((s) => (
                  <option key={s.id} value={s.id}>{s.supplier_code}</option>
                ))}
              </select>
            </div>
            <button onClick={handleViewBatches} className="px-4 py-2 bg-blue-600 text-white rounded text-sm hover:bg-blue-700">
              Load Batches
            </button>
          </div>
          {batches.length > 0 && <DataTable data={batches} columns={batchColumns} />}
        </div>
      )}
    </div>
  );
}
