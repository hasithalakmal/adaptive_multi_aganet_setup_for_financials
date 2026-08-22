"use client";
import { Fragment, useState, useEffect, useRef } from "react";
import {
  fileManagerApi, dataProcessorApi,
  ProcessResult, PaginatedResponse, Supplier, SupplierBatch,
  SupplierBatchInput, SupplierBatchOutput,
} from "@/lib/api/client";
import DataTable from "@/components/tables/DataTable";
import PieChart from "@/components/charts/PieChart";
import { ColumnDef } from "@tanstack/react-table";

type Tab = "status" | "upload" | "process" | "quarantine" | "publish" | "files";

const FILE_TYPES = ["csv", "xlsx", "xls", "xml", "pdf", "jpeg"];
const INPUT = "w-full border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500";
const TABS: { key: Tab; label: string }[] = [
  { key: "status",     label: "Batch Status" },
  { key: "upload",     label: "Upload File" },
  { key: "process",    label: "Process Data" },
  { key: "quarantine", label: "Handle Quarantines" },
  { key: "publish",    label: "Publish Data" },
  { key: "files",      label: "Files" },
];

export default function IngestDataPage() {
  const [tab, setTab] = useState<Tab>("status");
  const [msg, setMsg] = useState("");

  // ── All suppliers + batches (loaded once) ────────────────────────────────────
  const [suppliers, setSuppliers] = useState<Supplier[]>([]);
  const [allBatches, setAllBatches] = useState<SupplierBatch[]>([]);

  // ── Upload tab ───────────────────────────────────────────────────────────────
  const [uploadSupplierId, setUploadSupplierId] = useState<number | "">("");
  const [uploadBatchId, setUploadBatchId] = useState<number | "">("");
  const [uploadVersion, setUploadVersion] = useState(1);
  const [uploadFileType, setUploadFileType] = useState("csv");
  const fileRef = useRef<HTMLInputElement>(null);

  // ── Shared batch picker (all tabs except upload) ─────────────────────────────
  const [pickerSupplierId, setPickerSupplierId] = useState<number | "">("");
  const [activeBatchId, setActiveBatchId] = useState<number | "">("");
  const [activeBatch, setActiveBatch] = useState<SupplierBatch | null>(null);
  const [batchInputs, setBatchInputs] = useState<SupplierBatchInput[]>([]);
  const [batchOutputs, setBatchOutputs] = useState<SupplierBatchOutput[]>([]);

  // ── Process tab ──────────────────────────────────────────────────────────────
  const [processVersion, setProcessVersion] = useState<number | "">("");
  const [processResult, setProcessResult] = useState<ProcessResult | null>(null);

  // ── Quarantine tab ───────────────────────────────────────────────────────────
  const [quarVersion, setQuarVersion] = useState<number | "">("");
  const [quarData, setQuarData] = useState<{
    raw: PaginatedResponse; clean: PaginatedResponse; quarantine: PaginatedResponse;
  } | null>(null);
  const correctionFileRef = useRef<HTMLInputElement>(null);

  // ── Status counts ────────────────────────────────────────────────────────────
  const [statusCounts, setStatusCounts] = useState<{ total: number; clean: number; quarantine: number } | null>(null);
  const [statusLoading, setStatusLoading] = useState(false);

  // ── Initial load ─────────────────────────────────────────────────────────────
  useEffect(() => {
    fileManagerApi.getSuppliers().then(setSuppliers).catch(() => {});
    fileManagerApi.getBatches().then(setAllBatches).catch(() => {});
  }, []);

  // ── Upload: filter batches by selected supplier ───────────────────────────────
  const uploadBatches = uploadSupplierId
    ? allBatches.filter(b => b.supplier_id === Number(uploadSupplierId))
    : allBatches;

  // ── Picker: filter batches by selected supplier ───────────────────────────────
  const pickerBatches = pickerSupplierId
    ? allBatches.filter(b => b.supplier_id === Number(pickerSupplierId))
    : allBatches;

  // ── Active batch changed → load inputs + outputs (only on activeBatchId change) ─
  useEffect(() => {
    if (!activeBatchId) {
      setActiveBatch(null); setBatchInputs([]); setBatchOutputs([]);
      setStatusCounts(null); setQuarData(null); setProcessResult(null);
      setProcessVersion(""); setQuarVersion("");
      return;
    }
    // Find the batch object from the current allBatches snapshot
    setActiveBatch(allBatches.find(b => b.id === Number(activeBatchId)) ?? null);
    setStatusCounts(null);
    loadBatchData(Number(activeBatchId));
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [activeBatchId]);

  // ── When allBatches refreshes, update activeBatch label only (don't reload inputs) ─
  useEffect(() => {
    if (!activeBatchId) return;
    setActiveBatch(allBatches.find(b => b.id === Number(activeBatchId)) ?? null);
  }, [allBatches, activeBatchId]);

  async function loadBatchData(batchId: number) {
    setBatchInputs([]); setBatchOutputs([]);
    const [inputs, outputs] = await Promise.all([
      fileManagerApi.getBatchInputs(batchId),
      fileManagerApi.getBatchOutputs(batchId),
    ]).catch(() => [[], []] as [typeof batchInputs, typeof batchOutputs]);
    setBatchInputs(inputs);
    setBatchOutputs(outputs);
    if (inputs.length > 0) {
      const latest = Math.max(...inputs.map(i => i.version_id));
      setProcessVersion(latest);
      setQuarVersion(latest);
    }
  }

  // ── Status counts when on status tab ─────────────────────────────────────────
  useEffect(() => {
    if (tab !== "status" || !activeBatchId || batchInputs.length === 0) return;
    const latest = Math.max(...batchInputs.map(i => i.version_id));
    setStatusLoading(true);
    Promise.all([
      dataProcessorApi.getResults(Number(activeBatchId), latest, 1, 1),
      dataProcessorApi.getCleanData(Number(activeBatchId), latest, 1, 1),
      dataProcessorApi.getQuarantineData(Number(activeBatchId), latest, 1, 1),
    ])
      .then(([raw, clean, quar]) => setStatusCounts({ total: raw.total, clean: clean.total, quarantine: quar.total }))
      .catch(() => setStatusCounts(null))
      .finally(() => setStatusLoading(false));
  }, [tab, activeBatchId, batchInputs]);

  // ── Handlers ─────────────────────────────────────────────────────────────────
  async function handleUpload(e: React.FormEvent) {
    e.preventDefault();
    const file = fileRef.current?.files?.[0];
    if (!file || !uploadBatchId) return;
    const fd = new FormData();
    fd.append("file", file);
    fd.append("supplier_batch_id", String(uploadBatchId));
    fd.append("version_id", String(uploadVersion));
    fd.append("file_type", uploadFileType);
    try {
      await fileManagerApi.uploadFile(fd);
      const batchIdNum = Number(uploadBatchId);
      const supplierIdNum = Number(uploadSupplierId);
      // Refresh batches list
      fileManagerApi.getBatches().then(setAllBatches).catch(() => {});
      // Sync shared picker
      setPickerSupplierId(supplierIdNum);
      // If activeBatchId is already this batch, the useEffect won't re-fire — reload explicitly
      if (Number(activeBatchId) === batchIdNum) {
        await loadBatchData(batchIdNum);
      } else {
        setActiveBatchId(batchIdNum);
      }
      setMsg(`File uploaded as ${uploadFileType.toUpperCase()} (version ${uploadVersion}). Batch pre-selected — switch to Process Data.`);
    } catch (err: unknown) { setMsg(`Error: ${(err as Error).message}`); }
  }

  async function handleProcess(e: React.FormEvent) {
    e.preventDefault();
    if (!activeBatchId || processVersion === "") return;
    try {
      const result = await dataProcessorApi.process(Number(activeBatchId), Number(processVersion));
      setProcessResult(result);
      setMsg(`Processing complete: ${result.cleaned_count} clean, ${result.quarantine_count} quarantine.`);
      fileManagerApi.getBatchOutputs(Number(activeBatchId)).then(setBatchOutputs).catch(() => {});
    } catch (err: unknown) { setMsg(`Error: ${(err as Error).message}`); }
  }

  async function handleLoadQuarantine() {
    if (!activeBatchId || quarVersion === "") return;
    try {
      const [raw, clean, quarantine] = await Promise.all([
        dataProcessorApi.getResults(Number(activeBatchId), Number(quarVersion)),
        dataProcessorApi.getCleanData(Number(activeBatchId), Number(quarVersion)),
        dataProcessorApi.getQuarantineData(Number(activeBatchId), Number(quarVersion)),
      ]);
      setQuarData({ raw, clean, quarantine });
      setMsg("");
    } catch (err: unknown) { setMsg(`Error: ${(err as Error).message}`); }
  }

  async function handleCorrection(e: React.FormEvent) {
    e.preventDefault();
    const file = correctionFileRef.current?.files?.[0];
    if (!file || !activeBatchId || quarVersion === "") return;
    const nextVersion = batchInputs.length > 0 ? Math.max(...batchInputs.map(i => i.version_id)) + 1 : 2;
    const fd = new FormData();
    fd.append("file", file);
    fd.append("supplier_batch_id", String(activeBatchId));
    fd.append("version_id", String(nextVersion));
    fd.append("file_type", "csv");
    try {
      await fileManagerApi.uploadFile(fd);
      await dataProcessorApi.processCorrection(Number(activeBatchId), nextVersion);
      setMsg(`Correction (v${nextVersion}) uploaded and processed.`);
      const inputs = await fileManagerApi.getBatchInputs(Number(activeBatchId));
      setBatchInputs(inputs);
      fileManagerApi.getBatchOutputs(Number(activeBatchId)).then(setBatchOutputs).catch(() => {});
      handleLoadQuarantine();
    } catch (err: unknown) { setMsg(`Error: ${(err as Error).message}`); }
  }

  async function handlePublish(e: React.FormEvent) {
    e.preventDefault();
    if (!activeBatchId) return;
    try {
      await dataProcessorApi.publish(Number(activeBatchId));
      setMsg("Batch published to Gold Zone successfully.");
    } catch (err: unknown) { setMsg(`Error: ${(err as Error).message}`); }
  }

  function buildColumns(records: Record<string, unknown>[]): ColumnDef<Record<string, unknown>, unknown>[] {
    if (!records.length) return [];
    return Object.keys(records[0]).slice(0, 12).map(k => ({ accessorKey: k, header: k }));
  }

  const availableVersions = Array.from(new Set(batchInputs.map(i => i.version_id))).sort((a, b) => a - b);
  const nextCorrectionVersion = batchInputs.length > 0 ? Math.max(...batchInputs.map(i => i.version_id)) + 1 : 2;

  // ── Shared batch picker (non-upload tabs) ─────────────────────────────────────
  const sharedPicker = tab !== "upload" && (
    <div className="mb-6 flex flex-wrap gap-3 items-end max-w-2xl">
      <div className="w-44">
        <label className="block text-xs text-gray-500 mb-1">Supplier</label>
        <select
          value={pickerSupplierId}
          onChange={e => { setPickerSupplierId(e.target.value ? Number(e.target.value) : ""); setActiveBatchId(""); }}
          className={INPUT}
        >
          <option value="">All suppliers</option>
          {suppliers.map(s => <option key={s.id} value={s.id}>{s.supplier_code}</option>)}
        </select>
      </div>
      <div className="flex-1 min-w-[220px]">
        <label className="block text-xs text-gray-500 mb-1">Supplier Batch</label>
        <SearchableSelect
          value={String(activeBatchId)}
          onChange={v => setActiveBatchId(v ? Number(v) : "")}
          placeholder="Search batches…"
          options={pickerBatches.map(b => ({ value: String(b.id), label: `${b.supplier_batch_id} [${b.country}]` }))}
        />
      </div>
      {activeBatch && (
        <span className="text-xs text-gray-400 self-end mb-2">
          {availableVersions.length} version(s) uploaded
        </span>
      )}
    </div>
  );

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-800 mb-4">Ingest Data Batch</h2>

      <div className="flex gap-1 border-b mb-6 flex-wrap">
        {TABS.map(t => (
          <button key={t.key} onClick={() => { setTab(t.key); setMsg(""); }}
            className={`px-4 py-2 text-sm font-medium border-b-2 -mb-px transition-colors ${
              tab === t.key ? "border-blue-600 text-blue-600" : "border-transparent text-gray-500 hover:text-gray-700"
            }`}>
            {t.label}
          </button>
        ))}
      </div>

      {msg && (
        <div className={`mb-4 px-4 py-2 rounded text-sm ${msg.startsWith("Error") ? "bg-red-50 text-red-700" : "bg-green-50 text-green-700"}`}>
          {msg}
        </div>
      )}

      {sharedPicker}

      {/* ── Batch Status ──────────────────────────────────────────────────────── */}
      {tab === "status" && (
        <div className="space-y-6">
          {!activeBatchId ? (
            <p className="text-sm text-gray-500">Select a batch above to view its status.</p>
          ) : (
            <>
              <PipelineStages inputs={batchInputs} outputs={batchOutputs} counts={statusCounts} loading={statusLoading} />

              {batchInputs.length > 0 && (
                <div className="bg-white border rounded-lg p-4">
                  <h3 className="font-medium text-gray-700 mb-3">Upload History</h3>
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="text-left text-xs text-gray-500 uppercase border-b">
                        <th className="pb-2 pr-4">Version</th>
                        <th className="pb-2 pr-4">Type</th>
                        <th className="pb-2 pr-4">Stage</th>
                        <th className="pb-2 pr-4">Processed</th>
                        <th className="pb-2">Date</th>
                      </tr>
                    </thead>
                    <tbody>
                      {batchInputs.map(inp => {
                        const hasOutput = batchOutputs.some(o => o.version_id === inp.version_id);
                        return (
                          <tr key={inp.id} className="border-b last:border-0">
                            <td className="py-2 pr-4 font-mono font-medium">v{inp.version_id}</td>
                            <td className="py-2 pr-4 uppercase text-xs text-gray-600">{inp.input_file_type}</td>
                            <td className="py-2 pr-4">
                              <span className={`px-2 py-0.5 rounded text-xs ${inp.version_id === 1 ? "bg-blue-100 text-blue-700" : "bg-orange-100 text-orange-700"}`}>
                                {inp.version_id === 1 ? "Initial Upload" : "Correction"}
                              </span>
                            </td>
                            <td className="py-2 pr-4">
                              <span className={`text-xs font-medium ${hasOutput ? "text-green-600" : "text-gray-400"}`}>
                                {hasOutput ? "✓ Yes" : "○ Pending"}
                              </span>
                            </td>
                            <td className="py-2 text-xs text-gray-500">
                              {inp.created_at ? new Date(inp.created_at).toLocaleString() : "—"}
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              )}

              {statusCounts && statusCounts.total > 0 && (
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-white border rounded-lg p-4">
                    <PieChart title="Latest Processing Result" data={[
                      { name: "Clean", value: statusCounts.clean },
                      { name: "Quarantine", value: statusCounts.quarantine },
                      { name: "Other", value: Math.max(0, statusCounts.total - statusCounts.clean - statusCounts.quarantine) },
                    ].filter(d => d.value > 0)} />
                  </div>
                  <div className="bg-white border rounded-lg p-4 space-y-3">
                    <h3 className="font-medium text-gray-700">Latest Run Summary</h3>
                    <Stat label="Total Records" value={statusCounts.total} />
                    <Stat label="Clean" value={`${statusCounts.clean} (${statusCounts.total ? ((statusCounts.clean / statusCounts.total) * 100).toFixed(1) : 0}%)`} color="green" />
                    <Stat label="Quarantine" value={`${statusCounts.quarantine} (${statusCounts.total ? ((statusCounts.quarantine / statusCounts.total) * 100).toFixed(1) : 0}%)`} color="red" />
                    <Stat label="Corrections Applied" value={Math.max(0, batchInputs.length - 1)} />
                  </div>
                </div>
              )}
              {!statusLoading && statusCounts === null && batchOutputs.length === 0 && batchInputs.length > 0 && (
                <div className="bg-amber-50 text-amber-700 text-sm rounded px-4 py-3">
                  No processing results yet. Run "Process Data" for this batch first.
                </div>
              )}
            </>
          )}
        </div>
      )}

      {/* ── Upload ────────────────────────────────────────────────────────────── */}
      {tab === "upload" && (
        <form onSubmit={handleUpload} className="max-w-md space-y-4">
          <Field label="Supplier">
            <select value={uploadSupplierId} onChange={e => { setUploadSupplierId(e.target.value ? Number(e.target.value) : ""); setUploadBatchId(""); }} required className={INPUT}>
              <option value="">Select supplier</option>
              {suppliers.map(s => <option key={s.id} value={s.id}>{s.supplier_code}</option>)}
            </select>
          </Field>
          <Field label="Supplier Batch">
            <select value={uploadBatchId} onChange={e => setUploadBatchId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select batch</option>
              {uploadBatches.map(b => <option key={b.id} value={b.id}>{b.supplier_batch_id} [{b.country}]</option>)}
            </select>
            {uploadSupplierId && uploadBatches.length === 0 && (
              <p className="text-xs text-amber-600 mt-1">No batches for this supplier. Create one in Batch Manager first.</p>
            )}
          </Field>
          <Field label="Version ID">
            <input type="number" value={uploadVersion} onChange={e => setUploadVersion(Number(e.target.value))} min={1} required className={INPUT} />
            <p className="text-xs text-gray-400 mt-1">Use 1 for initial upload, 2+ for corrected re-uploads.</p>
          </Field>
          <Field label="File Type">
            <select value={uploadFileType} onChange={e => setUploadFileType(e.target.value)} required className={INPUT}>
              {FILE_TYPES.map(t => <option key={t} value={t}>{t.toUpperCase()}</option>)}
            </select>
          </Field>
          <Field label="File">
            <input
              type="file"
              accept=".csv,.xlsx,.xls,.xml,.pdf,.jpeg,.jpg"
              ref={fileRef}
              required
              className="text-sm"
              onChange={e => {
                const ext = e.target.files?.[0]?.name.split(".").pop()?.toLowerCase();
                if (ext && FILE_TYPES.includes(ext)) setUploadFileType(ext);
              }}
            />
            <p className="text-xs text-gray-400 mt-1">Accepted: CSV, XLSX, XLS, XML, PDF, JPEG. File type auto-detected from extension.</p>
          </Field>
          <Btn>Upload File</Btn>
        </form>
      )}

      {/* ── Process ───────────────────────────────────────────────────────────── */}
      {tab === "process" && (
        <div className="space-y-6">
          {!activeBatchId ? (
            <p className="text-sm text-gray-500">Select a batch above to continue.</p>
          ) : (
            <form onSubmit={handleProcess} className="max-w-md space-y-4">
              <Field label="Version to Process">
                {availableVersions.length > 0 ? (
                  <select value={processVersion} onChange={e => setProcessVersion(Number(e.target.value))} required className={INPUT}>
                    {availableVersions.map(v => <option key={v} value={v}>{v}</option>)}
                  </select>
                ) : (
                  <div className="text-sm text-amber-600 bg-amber-50 rounded px-3 py-2">
                    No versions uploaded yet. Upload a file first.
                  </div>
                )}
              </Field>
              {availableVersions.length > 0 && <Btn>Run Processing</Btn>}
            </form>
          )}

          {processResult && (
            <div className="grid grid-cols-2 gap-6 mt-4">
              <div className="bg-white rounded-lg border p-4 space-y-2">
                <h3 className="font-medium text-gray-700">Summary</h3>
                <Stat label="Total Records" value={processResult.total_records} />
                <Stat label="Clean" value={`${processResult.cleaned_count} (${processResult.cleaned_percentage.toFixed(1)}%)`} color="green" />
                <Stat label="Quarantine" value={`${processResult.quarantine_count} (${processResult.quarantine_percentage.toFixed(1)}%)`} color="red" />
              </div>
              <div className="bg-white rounded-lg border p-4">
                <PieChart title="Processing Outcome" data={[
                  { name: "Clean", value: processResult.cleaned_count },
                  { name: "Quarantine", value: processResult.quarantine_count },
                ]} />
              </div>
              {processResult.error_breakdown.length > 0 && (
                <div className="col-span-2 bg-white rounded-lg border p-4">
                  <h3 className="font-medium text-gray-700 mb-2">Error Breakdown by Field</h3>
                  <DataTable data={processResult.error_breakdown} columns={[
                    { accessorKey: "field_name", header: "Field" },
                    { accessorKey: "error_count", header: "Errors" },
                    { accessorKey: "percentage", header: "%" },
                  ]} />
                </div>
              )}
            </div>
          )}
        </div>
      )}

      {/* ── Quarantine ────────────────────────────────────────────────────────── */}
      {tab === "quarantine" && (
        <div className="space-y-6">
          {!activeBatchId ? (
            <p className="text-sm text-gray-500">Select a batch above to continue.</p>
          ) : (
            <>
              <div className="flex gap-3 items-end max-w-md">
                <div className="flex-1">
                  <Field label="Version to Inspect">
                    {availableVersions.length > 0 ? (
                      <select value={quarVersion} onChange={e => { setQuarVersion(Number(e.target.value)); setQuarData(null); }} className={INPUT}>
                        {availableVersions.map(v => <option key={v} value={v}>{v}</option>)}
                      </select>
                    ) : (
                      <div className="text-sm text-amber-600 bg-amber-50 rounded px-3 py-2">No versions available.</div>
                    )}
                  </Field>
                </div>
                {availableVersions.length > 0 && (
                  <button onClick={handleLoadQuarantine} className="px-4 py-2 bg-blue-600 text-white rounded text-sm hover:bg-blue-700 mb-0.5">
                    Load Data
                  </button>
                )}
              </div>

              {quarData && (
                <div className="space-y-4">
                  <div className="grid grid-cols-3 gap-4">
                    <StatCard label="Total Records" value={quarData.raw.total} color="blue" />
                    <StatCard label="Clean Records" value={quarData.clean.total} color="green" />
                    <StatCard label="Quarantine Records" value={quarData.quarantine.total} color="red" />
                  </div>

                  {quarData.quarantine.records.length > 0 && (
                    <div>
                      <h3 className="font-medium text-gray-700 mb-2">Quarantine Records (page 1)</h3>
                      <DataTable
                        data={quarData.quarantine.records as Record<string, unknown>[]}
                        columns={buildColumns(quarData.quarantine.records as Record<string, unknown>[])}
                      />
                    </div>
                  )}

                  {quarData.clean.records.length > 0 && (
                    <div>
                      <h3 className="font-medium text-gray-700 mb-2">Clean Records (page 1)</h3>
                      <DataTable
                        data={quarData.clean.records as Record<string, unknown>[]}
                        columns={buildColumns(quarData.clean.records as Record<string, unknown>[])}
                      />
                    </div>
                  )}

                  {quarData.quarantine.total > 0 && (
                    <div className="border-t pt-4">
                      <h3 className="font-medium text-gray-700 mb-1">Upload Corrected Quarantine CSV</h3>
                      <p className="text-xs text-gray-500 mb-3">
                        Will be saved as <strong>Version {nextCorrectionVersion}</strong>. Add <code>discard=true</code> or <code>bypass=true</code> columns before uploading.
                      </p>
                      <form onSubmit={handleCorrection} className="flex gap-3 items-center">
                        <input type="file" accept=".csv" ref={correctionFileRef} required className="text-sm" />
                        <Btn>Upload &amp; Reprocess</Btn>
                      </form>
                    </div>
                  )}
                </div>
              )}
            </>
          )}
        </div>
      )}

      {/* ── Publish ───────────────────────────────────────────────────────────── */}
      {tab === "publish" && (
        <div className="max-w-md space-y-4">
          {!activeBatchId ? (
            <p className="text-sm text-gray-500">Select a batch above to continue.</p>
          ) : (
            <>
              <div className="bg-blue-50 rounded-lg p-4 text-sm text-blue-800 space-y-1">
                <div><strong>Batch:</strong> {activeBatch?.supplier_batch_id}</div>
                <div><strong>Country:</strong> {activeBatch?.country}</div>
                <div><strong>Versions:</strong> {availableVersions.join(", ") || "—"}</div>
              </div>
              <p className="text-sm text-gray-600">
                Publishes all <strong>READY</strong> clean records for this batch to the Gold Zone and marks them <strong>PUBLISHED</strong>.
              </p>
              <form onSubmit={handlePublish}>
                <Btn>Publish to Gold Zone</Btn>
              </form>
            </>
          )}
        </div>
      )}

      {/* ── Files ─────────────────────────────────────────────────────────────── */}
      {tab === "files" && (
        <div className="space-y-4">
          {!activeBatchId ? (
            <p className="text-sm text-gray-500">Select a batch above to view its files.</p>
          ) : batchInputs.length === 0 ? (
            <p className="text-sm text-gray-500">No files found for this batch yet.</p>
          ) : (
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="bg-gray-50 text-left text-xs text-gray-600 uppercase">
                  <th className="p-2 border">Version</th>
                  <th className="p-2 border">Stage</th>
                  <th className="p-2 border">Date</th>
                  <th className="p-2 border">Downloads</th>
                </tr>
              </thead>
              <tbody>
                {batchInputs.map(inp => {
                  const output = batchOutputs.find(o => o.version_id === inp.version_id);
                  const bid = activeBatchId;
                  const vid = inp.version_id;
                  return (
                    <Fragment key={inp.id}>
                      <tr className="border-b hover:bg-gray-50">
                        <td className="p-2 border font-mono font-medium">v{vid}</td>
                        <td className="p-2 border">
                          <span className={`px-2 py-0.5 rounded text-xs ${vid === 1 ? "bg-blue-100 text-blue-700" : "bg-orange-100 text-orange-700"}`}>
                            {vid === 1 ? "Initial Upload" : "Correction"}
                          </span>
                        </td>
                        <td className="p-2 border text-xs text-gray-500">
                          {inp.created_at ? new Date(inp.created_at).toLocaleString() : "—"}
                        </td>
                        <td className="p-2 border">
                          <div className="flex gap-2 flex-wrap">
                            <DownloadLink href={`/api/bff/file-manager/download/original/${bid}/${vid}`} label={`Original .${inp.input_file_type}`} color="blue" />
                            <DownloadLink href={`/api/bff/file-manager/download/converted/${bid}/${vid}`} label="Converted CSV" color="blue" />
                            {output && (
                              <>
                                <DownloadLink href={`/api/bff/file-manager/download/clean/${bid}/${vid}`} label="Clean Data" color="green" />
                                <DownloadLink href={`/api/bff/file-manager/download/quarantine/${bid}/${vid}`} label="Quarantine Data" color="red" />
                              </>
                            )}
                            {!output && <span className="text-xs text-gray-400 italic">Process this version to get output files</span>}
                          </div>
                        </td>
                      </tr>
                    </Fragment>
                  );
                })}
              </tbody>
            </table>
          )}
        </div>
      )}
    </div>
  );
}

// ── Sub-components ──────────────────────────────────────────────────────────

function SearchableSelect({ options, value, onChange, placeholder }: {
  options: { value: string; label: string }[];
  value: string;
  onChange: (v: string) => void;
  placeholder?: string;
}) {
  const [search, setSearch] = useState("");
  const [open, setOpen] = useState(false);
  const filtered = options.filter(o => o.label.toLowerCase().includes(search.toLowerCase()));
  const selectedLabel = options.find(o => o.value === value)?.label ?? "";
  return (
    <div className="relative">
      <input
        value={open ? search : selectedLabel}
        onChange={e => { setSearch(e.target.value); setOpen(true); }}
        onFocus={() => { setOpen(true); setSearch(""); }}
        onBlur={() => setTimeout(() => setOpen(false), 150)}
        placeholder={placeholder}
        className={`${INPUT} ${!value ? "text-gray-400" : ""}`}
        autoComplete="off"
      />
      {open && (
        <div className="absolute z-20 w-full bg-white border rounded mt-1 max-h-52 overflow-y-auto shadow-lg">
          {filtered.length === 0
            ? <div className="px-3 py-2 text-sm text-gray-400">No results</div>
            : filtered.map(o => (
              <button key={o.value} type="button"
                onMouseDown={() => { onChange(o.value); setOpen(false); }}
                className={`w-full text-left px-3 py-2 text-sm hover:bg-blue-50 hover:text-blue-700 ${o.value === value ? "bg-blue-50 font-medium" : ""}`}>
                {o.label}
              </button>
            ))
          }
        </div>
      )}
    </div>
  );
}

function PipelineStages({ inputs, outputs, counts, loading }: {
  inputs: SupplierBatchInput[];
  outputs: SupplierBatchOutput[];
  counts: { total: number; clean: number; quarantine: number } | null;
  loading: boolean;
}) {
  const corrections = Math.max(0, inputs.length - 1);
  const stages = [
    { name: "Upload", done: inputs.length > 0, detail: inputs.length > 0 ? `${inputs.length} version(s)` : "Not started", sub: inputs.length > 0 ? `Latest: v${Math.max(...inputs.map(i => i.version_id))}` : "" },
    { name: "Process", done: outputs.length > 0, detail: loading ? "Loading…" : outputs.length > 0 ? `${outputs.length} run(s)` : "Not run", sub: counts ? `${counts.total} records` : "" },
    { name: "Corrections", done: corrections > 0, detail: corrections > 0 ? `${corrections} correction(s)` : "None", sub: "" },
    { name: "Publish", done: false, detail: "Use Publish tab", sub: "" },
  ];
  return (
    <div className="bg-white border rounded-lg p-6">
      <h3 className="font-medium text-gray-700 mb-6">Pipeline Progress</h3>
      <div className="flex items-start">
        {stages.map((s, i) => (
          <div key={i} className="flex-1 flex flex-col items-center relative">
            {i < stages.length - 1 && (
              <div className={`absolute top-5 left-1/2 w-full h-0.5 ${s.done ? "bg-green-400" : "bg-gray-200"}`} />
            )}
            <div className={`relative z-10 w-10 h-10 rounded-full flex items-center justify-center text-sm font-bold border-2 ${s.done ? "bg-green-500 border-green-500 text-white" : "bg-white border-gray-300 text-gray-400"}`}>
              {s.done ? "✓" : i + 1}
            </div>
            <div className="mt-2 text-sm font-medium text-gray-700 text-center">{s.name}</div>
            <div className="text-xs text-gray-500 text-center mt-0.5">{s.detail}</div>
            {s.sub && <div className="text-xs text-gray-400 text-center">{s.sub}</div>}
          </div>
        ))}
      </div>
    </div>
  );
}

function DownloadLink({ href, label, color }: { href: string; label: string; color: "blue" | "green" | "red" }) {
  const cls = { blue: "bg-blue-50 text-blue-700 hover:bg-blue-100 border-blue-200", green: "bg-green-50 text-green-700 hover:bg-green-100 border-green-200", red: "bg-red-50 text-red-700 hover:bg-red-100 border-red-200" }[color];
  return <a href={href} download className={`px-2 py-1 rounded text-xs border font-medium ${cls}`}>↓ {label}</a>;
}

function StatCard({ label, value, color }: { label: string; value: number; color: "blue" | "green" | "red" }) {
  const cls = { blue: "border-blue-200 bg-blue-50", green: "border-green-200 bg-green-50", red: "border-red-200 bg-red-50" }[color];
  const textCls = { blue: "text-blue-700", green: "text-green-700", red: "text-red-700" }[color];
  return (
    <div className={`border rounded-lg p-4 ${cls}`}>
      <div className={`text-2xl font-bold ${textCls}`}>{value}</div>
      <div className="text-sm text-gray-600 mt-1">{label}</div>
    </div>
  );
}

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

function Stat({ label, value, color }: { label: string; value: string | number; color?: "green" | "red" }) {
  return (
    <div className="flex justify-between text-sm">
      <span className="text-gray-500">{label}</span>
      <span className={`font-medium ${color === "green" ? "text-green-600" : color === "red" ? "text-red-600" : "text-gray-800"}`}>{value}</span>
    </div>
  );
}
