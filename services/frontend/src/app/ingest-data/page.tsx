"use client";
import { useState, useEffect, useRef } from "react";
import { fileManagerApi, dataProcessorApi, ProcessResult, PaginatedResponse, Supplier, SupplierBatch } from "@/lib/api/client";
import DataTable from "@/components/tables/DataTable";
import PieChart from "@/components/charts/PieChart";
import { ColumnDef } from "@tanstack/react-table";

type Tab = "upload" | "process" | "quarantine" | "publish";

export default function IngestDataPage() {
  const [tab, setTab] = useState<Tab>("upload");
  const [msg, setMsg] = useState("");
  const [suppliers, setSuppliers] = useState<Supplier[]>([]);
  const [batches, setBatches] = useState<SupplierBatch[]>([]);

  // Upload form
  const [uploadSupplierId, setUploadSupplierId] = useState<number | "">("");
  const [uploadBatchId, setUploadBatchId] = useState<number | "">("");
  const [versionId, setVersionId] = useState(1);
  const fileRef = useRef<HTMLInputElement>(null);

  // Process
  const [processBatchId, setProcessBatchId] = useState<number | "">("");
  const [processVersionId, setProcessVersionId] = useState(1);
  const [processResult, setProcessResult] = useState<ProcessResult | null>(null);

  // Results
  const [viewBatchId, setViewBatchId] = useState<number | "">("");
  const [viewVersionId, setViewVersionId] = useState(1);
  const [rawData, setRawData] = useState<PaginatedResponse | null>(null);
  const [cleanData, setCleanData] = useState<PaginatedResponse | null>(null);
  const [quarantineData, setQuarantineData] = useState<PaginatedResponse | null>(null);
  const correctionFileRef = useRef<HTMLInputElement>(null);

  // Publish
  const [publishBatchId, setPublishBatchId] = useState<number | "">("");

  useEffect(() => {
    fileManagerApi.getSuppliers().then(setSuppliers).catch(() => {});
  }, []);

  useEffect(() => {
    if (uploadSupplierId) {
      fileManagerApi.getBatches(Number(uploadSupplierId)).then(setBatches).catch(() => {});
    }
  }, [uploadSupplierId]);

  async function handleUpload(e: React.FormEvent) {
    e.preventDefault();
    if (!fileRef.current?.files?.[0]) return;
    const fd = new FormData();
    fd.append("supplier_id", String(uploadSupplierId));
    fd.append("supplier_batch_id", String(uploadBatchId));
    fd.append("version_id", String(versionId));
    fd.append("file", fileRef.current.files[0]);
    try {
      await fileManagerApi.uploadFile(fd);
      setMsg("File uploaded and converted to CSV.");
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handleProcess(e: React.FormEvent) {
    e.preventDefault();
    try {
      const result = await dataProcessorApi.process(Number(processBatchId), processVersionId);
      setProcessResult(result);
      setMsg(`Processing complete: ${result.cleaned_count} clean, ${result.quarantine_count} quarantine.`);
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handleLoadData() {
    try {
      const [raw, clean, quarantine] = await Promise.all([
        dataProcessorApi.getResults(Number(viewBatchId), viewVersionId),
        dataProcessorApi.getCleanData(Number(viewBatchId), viewVersionId),
        dataProcessorApi.getQuarantineData(Number(viewBatchId), viewVersionId),
      ]);
      setRawData(raw);
      setCleanData(clean);
      setQuarantineData(quarantine);
      setMsg("");
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handleCorrection(e: React.FormEvent) {
    e.preventDefault();
    if (!correctionFileRef.current?.files?.[0]) return;
    const fd = new FormData();
    fd.append("supplier_batch_id", String(viewBatchId));
    fd.append("version_id", String(viewVersionId + 1));
    fd.append("file", correctionFileRef.current.files[0]);
    try {
      await fileManagerApi.uploadFile(fd);
      await dataProcessorApi.processCorrection(Number(viewBatchId), viewVersionId + 1);
      setMsg("Correction file processed.");
      handleLoadData();
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handlePublish(e: React.FormEvent) {
    e.preventDefault();
    try {
      await dataProcessorApi.publish(Number(publishBatchId));
      setMsg("Batch published to Gold Zone.");
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  function buildColumns(records: Record<string, unknown>[]): ColumnDef<Record<string, unknown>, unknown>[] {
    if (!records.length) return [];
    return Object.keys(records[0]).slice(0, 12).map((k) => ({ accessorKey: k, header: k }));
  }

  const TABS: { key: Tab; label: string }[] = [
    { key: "upload", label: "Upload File" },
    { key: "process", label: "Process Data" },
    { key: "quarantine", label: "Handle Quarantines" },
    { key: "publish", label: "Publish Data" },
  ];

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-800 mb-4">Ingest Data Batch</h2>

      <div className="flex gap-1 border-b mb-6">
        {TABS.map((t) => (
          <button
            key={t.key}
            onClick={() => { setTab(t.key); setMsg(""); }}
            className={`px-4 py-2 text-sm font-medium border-b-2 -mb-px ${
              tab === t.key ? "border-blue-600 text-blue-600" : "border-transparent text-gray-500 hover:text-gray-700"
            }`}
          >
            {t.label}
          </button>
        ))}
      </div>

      {msg && (
        <div className={`mb-4 px-4 py-2 rounded text-sm ${msg.startsWith("Error") ? "bg-red-50 text-red-700" : "bg-green-50 text-green-700"}`}>
          {msg}
        </div>
      )}

      {/* Upload */}
      {tab === "upload" && (
        <form onSubmit={handleUpload} className="max-w-md space-y-4">
          <Field label="Supplier">
            <select value={uploadSupplierId} onChange={(e) => setUploadSupplierId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select supplier</option>
              {suppliers.map((s) => <option key={s.id} value={s.id}>{s.supplier_code}</option>)}
            </select>
          </Field>
          <Field label="Supplier Batch">
            <select value={uploadBatchId} onChange={(e) => setUploadBatchId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select batch</option>
              {batches.map((b) => <option key={b.id} value={b.id}>{b.supplier_batch_id}</option>)}
            </select>
          </Field>
          <Field label="Version ID">
            <input type="number" value={versionId} onChange={(e) => setVersionId(Number(e.target.value))} min={1} required className={INPUT} />
          </Field>
          <Field label="File (CSV / XLSX / XLS / XML / PDF / JPEG)">
            <input type="file" accept=".csv,.xlsx,.xls,.xml,.pdf,.jpeg,.jpg" ref={fileRef} required className="text-sm" />
          </Field>
          <Btn>Upload File</Btn>
        </form>
      )}

      {/* Process */}
      {tab === "process" && (
        <div className="space-y-6">
          <form onSubmit={handleProcess} className="max-w-md space-y-4">
            <Field label="Supplier Batch ID (DB id)">
              <input type="number" value={processBatchId} onChange={(e) => setProcessBatchId(Number(e.target.value))} required className={INPUT} />
            </Field>
            <Field label="Version ID">
              <input type="number" value={processVersionId} onChange={(e) => setProcessVersionId(Number(e.target.value))} min={1} required className={INPUT} />
            </Field>
            <Btn>Run Processing</Btn>
          </form>

          {processResult && (
            <div className="grid grid-cols-2 gap-6">
              <div className="bg-white rounded-lg border p-4 space-y-2">
                <h3 className="font-medium text-gray-700">Summary</h3>
                <Stat label="Total Records" value={processResult.total_records} />
                <Stat label="Cleaned" value={`${processResult.cleaned_count} (${processResult.cleaned_percentage}%)`} />
                <Stat label="Quarantine" value={`${processResult.quarantine_count} (${processResult.quarantine_percentage}%)`} />
              </div>
              <div className="bg-white rounded-lg border p-4">
                <PieChart
                  title="Processing Outcome"
                  data={[
                    { name: "Clean", value: processResult.cleaned_count },
                    { name: "Quarantine", value: processResult.quarantine_count },
                  ]}
                />
              </div>
              {processResult.error_breakdown.length > 0 && (
                <div className="col-span-2 bg-white rounded-lg border p-4">
                  <h3 className="font-medium text-gray-700 mb-2">Error Breakdown</h3>
                  <DataTable
                    data={processResult.error_breakdown}
                    columns={[
                      { accessorKey: "field_name", header: "Field" },
                      { accessorKey: "error_count", header: "Error Count" },
                      { accessorKey: "percentage", header: "%" },
                    ]}
                  />
                </div>
              )}
            </div>
          )}
        </div>
      )}

      {/* Quarantine */}
      {tab === "quarantine" && (
        <div className="space-y-6">
          <div className="flex gap-3 items-end max-w-md">
            <Field label="Batch ID">
              <input type="number" value={viewBatchId} onChange={(e) => setViewBatchId(Number(e.target.value))} className={INPUT} />
            </Field>
            <Field label="Version ID">
              <input type="number" value={viewVersionId} onChange={(e) => setViewVersionId(Number(e.target.value))} min={1} className={INPUT} />
            </Field>
            <button onClick={handleLoadData} className="px-4 py-2 bg-blue-600 text-white rounded text-sm hover:bg-blue-700 mb-0.5">
              Load
            </button>
          </div>

          {quarantineData && (
            <div className="space-y-4">
              <h3 className="font-medium text-gray-700">Quarantine Records ({quarantineData.total} total)</h3>
              <DataTable data={quarantineData.records as Record<string, unknown>[]} columns={buildColumns(quarantineData.records as Record<string, unknown>[])} />

              <div className="border-t pt-4">
                <h3 className="font-medium text-gray-700 mb-2">Upload Corrected Quarantine CSV</h3>
                <form onSubmit={handleCorrection} className="flex gap-3 items-end">
                  <input type="file" accept=".csv" ref={correctionFileRef} required className="text-sm" />
                  <Btn>Upload &amp; Reprocess</Btn>
                </form>
                <p className="text-xs text-gray-400 mt-1">
                  Add <code>discard=true</code> or <code>bypass=true</code> columns to the CSV before uploading.
                </p>
              </div>
            </div>
          )}

          {cleanData && (
            <div>
              <h3 className="font-medium text-gray-700 mb-2">Clean Records ({cleanData.total} total)</h3>
              <DataTable data={cleanData.records as Record<string, unknown>[]} columns={buildColumns(cleanData.records as Record<string, unknown>[])} />
            </div>
          )}
        </div>
      )}

      {/* Publish */}
      {tab === "publish" && (
        <form onSubmit={handlePublish} className="max-w-md space-y-4">
          <Field label="Supplier Batch ID (DB id)">
            <input type="number" value={publishBatchId} onChange={(e) => setPublishBatchId(Number(e.target.value))} required className={INPUT} />
          </Field>
          <p className="text-sm text-gray-500">
            This will publish all READY clean records for the batch to the Gold Zone (Financial API) and mark them PUBLISHED.
          </p>
          <Btn>Publish to Gold Zone</Btn>
        </form>
      )}
    </div>
  );
}

const INPUT = "w-full border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500";

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <div>
      <label className="block text-sm font-medium text-gray-700 mb-1">{label}</label>
      {children}
    </div>
  );
}

function Btn({ children }: { children: React.ReactNode }) {
  return (
    <button type="submit" className="px-4 py-2 bg-blue-600 text-white rounded text-sm hover:bg-blue-700">
      {children}
    </button>
  );
}

function Stat({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="flex justify-between text-sm">
      <span className="text-gray-500">{label}</span>
      <span className="font-medium text-gray-800">{value}</span>
    </div>
  );
}
