"use client";
import { useState, useEffect, useCallback } from "react";

// ── Types ──────────────────────────────────────────────────────────────────────

interface GroundTruth {
  supplier_code: string;
  file_format: string;
  expected_error_rate_pct: number;
  error_types: string[] | string;
  description: string;
}

// ── Helpers ────────────────────────────────────────────────────────────────────

function parseErrors(et: string[] | string): string[] {
  if (!et) return [];
  if (typeof et === "string") {
    try { return JSON.parse(et); } catch { return [et]; }
  }
  return et;
}

// Static dataset metadata (years, approximate row count per year, country)
const DATASET_META: Record<string, { country: string; batches: string[]; rowsPerYear: number }> = {
  quantfeed:            { country: "US",    batches: ["2018","2019","2020","2021","2022","2023","2024"], rowsPerYear: 37500 },
  northstar:            { country: "US/CA", batches: ["2019","2020","2021","2022","2023","2024"],       rowsPerYear: 31000 },
  eurometrics:          { country: "EU",    batches: ["2020","2021","2022","2023","2024"],              rowsPerYear: 19500 },
  asialink:             { country: "APAC",  batches: ["2019","2020","2021","2022","2023","2024"],       rowsPerYear: 15800 },
  premium_fundamentals: { country: "Global",batches: ["2017","2018","2019","2020","2021","2022","2023","2024"], rowsPerYear: 12000 },
  emerging_edge:        { country: "EM",    batches: ["2020","2021","2022","2023","2024"],              rowsPerYear: 18200 },
  alpha_reports:        { country: "US",    batches: ["2020","2021","2022","2023","2024"],              rowsPerYear: 9100  },
  snapshotdb:           { country: "US",    batches: ["2020","2021","2022","2023","2024"],              rowsPerYear: 2800  },
};

function ambiguityLevel(pct: number): { label: string; cls: string; note: string } {
  if (pct >= 20) return { label: "Very High", cls: "bg-red-100 text-red-700",    note: "Significant data quality issues; OCR or encoding challenges" };
  if (pct >= 12) return { label: "High",      cls: "bg-orange-100 text-orange-700", note: "Multiple error types; cross-field inconsistencies" };
  if (pct >= 6)  return { label: "Medium",    cls: "bg-yellow-100 text-yellow-700", note: "Moderate errors; mixed currencies or format issues" };
  return              { label: "Low",        cls: "bg-green-100 text-green-700",  note: "Clean data with minor numeric or formatting issues" };
}

// ── UI Components ──────────────────────────────────────────────────────────────

const FORMAT_COLORS: Record<string, string> = {
  CSV:  "bg-blue-100 text-blue-700",
  XLSX: "bg-green-100 text-green-700",
  XML:  "bg-purple-100 text-purple-700",
  PDF:  "bg-red-100 text-red-700",
  JPEG: "bg-orange-100 text-orange-700",
};

function FormatBadge({ format }: { format: string }) {
  const cls = FORMAT_COLORS[format] ?? "bg-gray-100 text-gray-600";
  return <span className={`px-2 py-0.5 rounded text-xs font-semibold ${cls}`}>{format}</span>;
}

function AmbiguityBadge({ pct }: { pct: number }) {
  const { label, cls } = ambiguityLevel(pct);
  return <span className={`px-2 py-0.5 rounded text-xs font-medium ${cls}`}>{label}</span>;
}

function Skeleton() {
  return <div className="animate-pulse bg-gray-200 rounded h-24 w-full" />;
}

function EmptyState({ msg }: { msg?: string }) {
  return (
    <div className="flex items-center justify-center h-16 text-sm text-gray-400 bg-gray-50 rounded border border-dashed">
      {msg ?? "No data"}
    </div>
  );
}

// ── Dataset Card ───────────────────────────────────────────────────────────────

function DatasetCard({ gt }: { gt: GroundTruth }) {
  const [expanded, setExpanded] = useState(false);
  const meta = DATASET_META[gt.supplier_code];
  const errorTypes = parseErrors(gt.error_types);
  const { label: ambLabel, cls: ambCls, note: ambNote } = ambiguityLevel(gt.expected_error_rate_pct);
  const years = meta?.batches ?? [];
  const totalRows = meta ? meta.rowsPerYear * meta.batches.length : 0;

  return (
    <div className="bg-white border rounded-xl overflow-hidden shadow-sm">
      {/* Header row */}
      <div
        className="flex items-start justify-between p-4 cursor-pointer hover:bg-gray-50 transition-colors"
        onClick={() => setExpanded(!expanded)}
      >
        <div className="flex items-start gap-3 flex-1 min-w-0">
          <FormatBadge format={gt.file_format} />
          <div className="min-w-0">
            <h3 className="text-sm font-semibold text-gray-800">{gt.supplier_code}</h3>
            <p className="text-xs text-gray-500 mt-0.5">{gt.description}</p>
          </div>
        </div>
        <div className="flex items-center gap-4 ml-4 flex-shrink-0">
          <div className="text-right">
            <AmbiguityBadge pct={gt.expected_error_rate_pct} />
            <p className="text-xs text-gray-400 mt-0.5">Data ambiguity</p>
          </div>
          <div className="text-right">
            <span className="text-sm font-bold text-gray-700">{gt.expected_error_rate_pct}%</span>
            <p className="text-xs text-gray-400">Expected errors</p>
          </div>
          <span className="text-gray-400 text-sm">{expanded ? "▲" : "▼"}</span>
        </div>
      </div>

      {/* Static KPI strip */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-0 border-t text-center divide-x bg-gray-50">
        {[
          { label: "File Format",       value: gt.file_format },
          { label: "Year Range",        value: years.length > 0 ? `${years[0]} – ${years[years.length - 1]}` : "—" },
          { label: "Batches",           value: years.length },
          { label: "Est. Total Rows",   value: totalRows.toLocaleString() },
        ].map((k) => (
          <div key={k.label} className="py-2 px-3">
            <div className="text-sm font-bold text-gray-700">{k.value}</div>
            <div className="text-xs text-gray-400">{k.label}</div>
          </div>
        ))}
      </div>

      {/* Expanded detail */}
      {expanded && (
        <div className="border-t p-4 space-y-4 bg-white">

          {/* Data characteristics */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">Dataset Characteristics</h4>
              <div className="space-y-1.5 text-xs text-gray-600">
                <div className="flex justify-between border-b pb-1">
                  <span className="text-gray-500">Format</span>
                  <FormatBadge format={gt.file_format} />
                </div>
                <div className="flex justify-between border-b pb-1">
                  <span className="text-gray-500">Country / Region</span>
                  <span className="font-medium">{meta?.country ?? "—"}</span>
                </div>
                <div className="flex justify-between border-b pb-1">
                  <span className="text-gray-500">Year Range</span>
                  <span className="font-medium">
                    {years.length > 0 ? `${years[0]} – ${years[years.length - 1]} (${years.length} batches)` : "—"}
                  </span>
                </div>
                <div className="flex justify-between border-b pb-1">
                  <span className="text-gray-500">Est. Rows / Year</span>
                  <span className="font-medium">{meta ? meta.rowsPerYear.toLocaleString() : "—"}</span>
                </div>
                <div className="flex justify-between border-b pb-1">
                  <span className="text-gray-500">Est. Total Rows</span>
                  <span className="font-medium">{totalRows.toLocaleString()}</span>
                </div>
                <div className="flex justify-between border-b pb-1">
                  <span className="text-gray-500">Expected Error Rate</span>
                  <span className="font-bold text-orange-600">{gt.expected_error_rate_pct}%</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-500">Data Ambiguity</span>
                  <AmbiguityBadge pct={gt.expected_error_rate_pct} />
                </div>
              </div>
              <p className="mt-2 text-xs text-gray-400 italic">{ambNote}</p>
            </div>

            {/* Error types */}
            <div>
              <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">
                Injected Error Types ({errorTypes.length})
              </h4>
              {errorTypes.length > 0 ? (
                <div className="flex flex-wrap gap-1.5">
                  {errorTypes.map((e) => (
                    <span
                      key={e}
                      className="px-2 py-1 bg-red-50 text-red-700 border border-red-100 rounded text-xs"
                    >
                      {e.replace(/_/g, " ")}
                    </span>
                  ))}
                </div>
              ) : <EmptyState msg="No error type metadata" />}

              <div className="mt-3 p-3 bg-amber-50 border border-amber-100 rounded text-xs text-amber-800">
                <span className="font-semibold">Evaluation note:</span> These error types are injected at known rates to test whether each AI model+pattern combination can correctly identify and quarantine them. Results are shown in the Ingestion Dashboard.
              </div>
            </div>
          </div>

          {/* Year batch table */}
          <div>
            <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">Annual Batch Details</h4>
            <div className="overflow-x-auto">
              <table className="w-full text-xs border-collapse">
                <thead>
                  <tr className="bg-gray-50 text-gray-500 uppercase text-left">
                    {["Batch Year", "Est. Rows", "Country", "Format", "Exp. Error Rate", "Difficulty"].map((h) => (
                      <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {years.map((year) => {
                    const { label, cls } = ambiguityLevel(gt.expected_error_rate_pct);
                    return (
                      <tr key={year} className="border-b hover:bg-gray-50">
                        <td className="p-2 border font-medium text-gray-700">{year}</td>
                        <td className="p-2 border text-right">{meta ? meta.rowsPerYear.toLocaleString() : "—"}</td>
                        <td className="p-2 border text-gray-500">{meta?.country ?? "—"}</td>
                        <td className="p-2 border"><FormatBadge format={gt.file_format} /></td>
                        <td className="p-2 border text-right font-medium text-orange-600">{gt.expected_error_rate_pct}%</td>
                        <td className="p-2 border">
                          <span className={`px-1.5 py-0.5 rounded text-xs font-medium ${cls}`}>{label}</span>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

// ── Summary table ──────────────────────────────────────────────────────────────

function SummaryTable({ groundTruth }: { groundTruth: GroundTruth[] }) {
  return (
    <div className="bg-white border rounded-lg overflow-hidden">
      <div className="p-4 border-b">
        <h3 className="text-sm font-medium text-gray-700">All Datasets at a Glance</h3>
        <p className="text-xs text-gray-400 mt-0.5">Static ground truth — does not change across AI model runs</p>
      </div>
      <div className="overflow-x-auto">
        <table className="w-full text-xs border-collapse">
          <thead>
            <tr className="bg-gray-50 text-gray-600 uppercase tracking-wide text-left">
              {["Supplier", "Format", "Country", "Years", "Batches", "Est. Rows", "Error Rate", "Ambiguity", "Error Types"].map((h) => (
                <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {groundTruth.map((gt) => {
              const meta = DATASET_META[gt.supplier_code];
              const years = meta?.batches ?? [];
              const totalRows = meta ? meta.rowsPerYear * meta.batches.length : 0;
              const errTypes = parseErrors(gt.error_types);
              const { label: ambLabel, cls: ambCls } = ambiguityLevel(gt.expected_error_rate_pct);
              return (
                <tr key={gt.supplier_code} className="border-b hover:bg-gray-50">
                  <td className="p-2 border font-medium text-gray-800">{gt.supplier_code}</td>
                  <td className="p-2 border"><FormatBadge format={gt.file_format} /></td>
                  <td className="p-2 border text-gray-500">{meta?.country ?? "—"}</td>
                  <td className="p-2 border text-gray-500">
                    {years.length > 0 ? `${years[0]}–${years[years.length - 1]}` : "—"}
                  </td>
                  <td className="p-2 border text-center">{years.length}</td>
                  <td className="p-2 border text-right">{totalRows.toLocaleString()}</td>
                  <td className="p-2 border text-right font-bold text-orange-600">{gt.expected_error_rate_pct}%</td>
                  <td className="p-2 border">
                    <span className={`px-1.5 py-0.5 rounded text-xs font-medium ${ambCls}`}>{ambLabel}</span>
                  </td>
                  <td className="p-2 border text-gray-500 max-w-xs" title={errTypes.join(", ")}>
                    {errTypes.slice(0, 2).map((e) => e.replace(/_/g, " ")).join("; ")}
                    {errTypes.length > 2 && <span className="text-gray-400"> +{errTypes.length - 2} more</span>}
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// ── Main Page ──────────────────────────────────────────────────────────────────

export default function DataSetDetailsPage() {
  const [loading, setLoading] = useState(false);
  const [groundTruth, setGroundTruth] = useState<GroundTruth[]>([]);
  const [filterFormat, setFilterFormat] = useState("all");

  const fetchAll = useCallback(async () => {
    setLoading(true);
    try {
      const res = await fetch("/api/bff/dashboard/ground-truth");
      if (res.ok) setGroundTruth(await res.json());
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { fetchAll(); }, [fetchAll]);

  const formats = ["all", ...Array.from(new Set(groundTruth.map((g) => g.file_format)))];
  const filtered = filterFormat === "all" ? groundTruth : groundTruth.filter((g) => g.file_format === filterFormat);

  const avgExpError = groundTruth.length > 0
    ? (groundTruth.reduce((a, g) => a + g.expected_error_rate_pct, 0) / groundTruth.length).toFixed(1)
    : "0.0";

  const totalEstRows = groundTruth.reduce((acc, gt) => {
    const meta = DATASET_META[gt.supplier_code];
    return acc + (meta ? meta.rowsPerYear * meta.batches.length : 0);
  }, 0);

  return (
    <div className="space-y-5">
      {/* Header */}
      <div className="flex items-center justify-between flex-wrap gap-3">
        <div>
          <h2 className="text-xl font-semibold text-gray-800">Data Set Details</h2>
          <p className="text-sm text-gray-500 mt-0.5">
            Static characteristics of the 8 financial datasets used in Phase 2 evaluation.
            Execution results and AI model comparisons are in the <strong>Ingestion Dashboard</strong>.
          </p>
        </div>
        <button onClick={fetchAll} disabled={loading}
          className="px-3 py-1.5 bg-blue-600 text-white text-sm rounded hover:bg-blue-700 disabled:opacity-50">
          {loading ? "Loading…" : "↻ Refresh"}
        </button>
      </div>

      {/* Summary KPIs */}
      {loading ? <Skeleton /> : (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
          {[
            { label: "Total Datasets",    value: groundTruth.length,            color: "border-blue-400" },
            { label: "Est. Total Rows",   value: totalEstRows.toLocaleString(), color: "border-gray-400" },
            { label: "Avg Expected Error",value: `${avgExpError}%`,             color: "border-orange-400" },
            { label: "File Formats",      value: formats.length - 1,            color: "border-purple-400" },
          ].map((k) => (
            <div key={k.label} className={`bg-white rounded-lg border p-4 border-l-4 ${k.color}`}>
              <div className="text-xs text-gray-500 uppercase tracking-wide">{k.label}</div>
              <div className="text-xl font-bold text-gray-800 mt-1">{k.value}</div>
            </div>
          ))}
        </div>
      )}

      {/* Summary table */}
      {!loading && groundTruth.length > 0 && <SummaryTable groundTruth={groundTruth} />}

      {/* Format filter */}
      {!loading && (
        <div className="flex items-center gap-3">
          <span className="text-sm text-gray-600">Filter by format:</span>
          <div className="flex gap-1">
            {formats.map((f) => (
              <button key={f} onClick={() => setFilterFormat(f)}
                className={`px-3 py-1 text-xs rounded border transition-colors ${
                  filterFormat === f
                    ? "bg-blue-600 text-white border-blue-600"
                    : "bg-white text-gray-600 border-gray-300 hover:bg-gray-50"
                }`}>
                {f === "all" ? "All Formats" : f}
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Dataset cards */}
      {loading ? (
        <div className="space-y-3"><Skeleton /><Skeleton /><Skeleton /></div>
      ) : filtered.length > 0 ? (
        <div className="space-y-3">
          {filtered.map((gt) => (
            <DatasetCard key={gt.supplier_code} gt={gt} />
          ))}
        </div>
      ) : (
        <EmptyState msg="No datasets match the selected format" />
      )}
    </div>
  );
}
