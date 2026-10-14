"use client";
import { useState, useEffect, useCallback } from "react";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip as RTooltip, Legend,
  ResponsiveContainer, PieChart as RPieChart, Pie, Cell,
} from "recharts";

// ── Types ──────────────────────────────────────────────────────────────────────

interface BatchStat {
  batch_id: number;
  batch_name: string;
  batch_year: number | null;
  clean_count: number;
  quarantine_count: number;
}

interface SupplierStat {
  supplier_code: string;
  total_clean: number;
  total_quarantine: number;
  batches: BatchStat[];
}

interface GroundTruth {
  supplier_code: string;
  file_format: string;
  expected_error_rate_pct: number;
  error_types: string[] | string;
  description: string;
}

interface RuleAssoc {
  id: number;
  supplier_id: number;
  type: "VALIDATE" | "TRANSFORM";
  key_name: string;
  country: string;
  is_active: boolean;
  params: { field_name: string; type: string }[];
}

// ── Helpers ────────────────────────────────────────────────────────────────────

function parseErrors(et: string[] | string): string[] {
  if (!et) return [];
  if (typeof et === "string") {
    try { return JSON.parse(et); } catch { return [et]; }
  }
  return et;
}

function deviation(actual: number, expected: number): { abs: number; pp: number; dir: "over" | "under" | "on" } {
  const abs = actual - expected;
  const pp = expected > 0 ? ((actual - expected) / expected) * 100 : 0;
  const dir = abs > 2 ? "over" : abs < -2 ? "under" : "on";
  return { abs, pp, dir };
}

function DeviationBadge({ actual, expected }: { actual: number; expected: number }) {
  const { abs, pp, dir } = deviation(actual, expected);
  const cls = dir === "on"
    ? "bg-green-100 text-green-700"
    : dir === "over"
      ? "bg-orange-100 text-orange-700"
      : "bg-red-100 text-red-700";
  const sign = abs >= 0 ? "+" : "";
  return (
    <span className={`px-2 py-0.5 rounded text-xs font-medium ${cls}`}>
      {sign}{abs.toLocaleString()} ({sign}{pp.toFixed(1)}%)
    </span>
  );
}

function Skeleton() {
  return <div className="animate-pulse bg-gray-200 rounded h-32 w-full" />;
}

function EmptyState({ msg }: { msg?: string }) {
  return (
    <div className="flex items-center justify-center h-20 text-sm text-gray-400 bg-gray-50 rounded border border-dashed">
      {msg ?? "No data"}
    </div>
  );
}

// ── Format badge ───────────────────────────────────────────────────────────────

const FORMAT_COLORS: Record<string, string> = {
  CSV: "bg-blue-100 text-blue-700",
  XLSX: "bg-green-100 text-green-700",
  XML: "bg-purple-100 text-purple-700",
  PDF: "bg-red-100 text-red-700",
  JPEG: "bg-orange-100 text-orange-700",
};

function FormatBadge({ format }: { format: string }) {
  const cls = FORMAT_COLORS[format] ?? "bg-gray-100 text-gray-600";
  return <span className={`px-2 py-0.5 rounded text-xs font-semibold ${cls}`}>{format}</span>;
}

// ── Risk badge ─────────────────────────────────────────────────────────────────

function RiskBadge({ pct }: { pct: number }) {
  if (pct >= 15) return <span className="px-2 py-0.5 rounded text-xs font-medium bg-red-100 text-red-700">High ({pct}%)</span>;
  if (pct >= 8) return <span className="px-2 py-0.5 rounded text-xs font-medium bg-orange-100 text-orange-700">Medium ({pct}%)</span>;
  return <span className="px-2 py-0.5 rounded text-xs font-medium bg-yellow-100 text-yellow-700">Low ({pct}%)</span>;
}

// ── Per-year deviation bar chart ───────────────────────────────────────────────

function YearDeviationChart({
  batches, expectedRate,
}: {
  batches: BatchStat[];
  expectedRate: number;
}) {
  const data = batches
    .filter((b) => b.batch_year !== null)
    .sort((a, b) => (a.batch_year ?? 0) - (b.batch_year ?? 0))
    .map((b) => {
      const total = b.clean_count + b.quarantine_count;
      const expQ = Math.round((expectedRate / 100) * total);
      const actQ = b.quarantine_count;
      return {
        year: b.batch_year!,
        "Expected Quarantine": expQ,
        "Actual Quarantine": actQ,
        "Clean": b.clean_count,
      };
    });
  if (!data.length) return <EmptyState />;
  return (
    <ResponsiveContainer width="100%" height={180}>
      <BarChart data={data} margin={{ top: 4, right: 8, left: 0, bottom: 4 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="year" tick={{ fontSize: 9 }} />
        <YAxis tick={{ fontSize: 9 }} />
        <RTooltip formatter={(v: number) => v.toLocaleString()} />
        <Legend wrapperStyle={{ fontSize: 9 }} />
        <Bar dataKey="Expected Quarantine" fill="#94A3B8" />
        <Bar dataKey="Actual Quarantine" fill="#F59E0B" />
        <Bar dataKey="Clean" fill="#10B981" />
      </BarChart>
    </ResponsiveContainer>
  );
}

// ── Supplier Card ──────────────────────────────────────────────────────────────

function SupplierCard({
  gt, stat, rules,
}: {
  gt: GroundTruth;
  stat: SupplierStat | undefined;
  rules: RuleAssoc[];
}) {
  const [expanded, setExpanded] = useState(false);
  const errorTypes = parseErrors(gt.error_types);
  const total = (stat?.total_clean ?? 0) + (stat?.total_quarantine ?? 0);
  const expQ = Math.round((gt.expected_error_rate_pct / 100) * total);
  const actQ = stat?.total_quarantine ?? 0;
  const actClean = stat?.total_clean ?? 0;
  const expClean = total - expQ;
  const devQ = deviation(actQ, expQ);
  const years = stat?.batches
    .filter((b) => b.batch_year !== null)
    .map((b) => b.batch_year!)
    .sort() ?? [];

  const validateRules = rules.filter((r) => r.type === "VALIDATE");
  const transformRules = rules.filter((r) => r.type === "TRANSFORM");

  // Coverage: how many error types have at least one rule addressing them
  // (heuristic: count rules vs error types)
  const coverageRatio = errorTypes.length > 0 ? Math.min(100, Math.round((rules.length / Math.max(1, errorTypes.length)) * 100)) : 0;
  const coverageCls = coverageRatio >= 80 ? "bg-green-100 text-green-700" : coverageRatio >= 50 ? "bg-yellow-100 text-yellow-700" : "bg-red-100 text-red-700";

  return (
    <div className="bg-white border rounded-xl overflow-hidden">
      {/* Header */}
      <div
        className="flex items-start justify-between p-4 cursor-pointer hover:bg-gray-50 transition-colors"
        onClick={() => setExpanded(!expanded)}
      >
        <div className="flex items-start gap-3 flex-1 min-w-0">
          <div className="mt-0.5"><FormatBadge format={gt.file_format} /></div>
          <div className="min-w-0">
            <h3 className="text-sm font-semibold text-gray-800">{gt.supplier_code}</h3>
            <p className="text-xs text-gray-500 mt-0.5 truncate">{gt.description}</p>
            <div className="flex items-center gap-2 mt-1 flex-wrap">
              <span className="text-xs text-gray-400">Years: {years.join(", ") || "—"}</span>
              <span className="text-xs text-gray-400">·</span>
              <span className="text-xs text-gray-400">{total.toLocaleString()} records</span>
            </div>
          </div>
        </div>
        <div className="flex items-center gap-3 ml-4 flex-shrink-0">
          <div className="text-right">
            <RiskBadge pct={gt.expected_error_rate_pct} />
            <p className="text-xs text-gray-400 mt-0.5">Error risk</p>
          </div>
          <div className="text-right">
            <span className={`px-2 py-0.5 rounded text-xs font-medium ${coverageCls}`}>{coverageRatio}%</span>
            <p className="text-xs text-gray-400 mt-0.5">Rule coverage</p>
          </div>
          <span className="text-gray-400 text-sm">{expanded ? "▲" : "▼"}</span>
        </div>
      </div>

      {/* KPI row (always visible) */}
      <div className="grid grid-cols-2 md:grid-cols-5 gap-0 border-t text-center divide-x">
        {[
          { label: "Total Records", value: total.toLocaleString(), cls: "text-gray-700" },
          { label: "Exp. Quarantine", value: expQ.toLocaleString(), cls: "text-gray-500" },
          { label: "Act. Quarantine", value: actQ.toLocaleString(), cls: actQ > expQ ? "text-orange-600" : actQ < expQ ? "text-red-600" : "text-green-600" },
          { label: "Act. Clean", value: actClean.toLocaleString(), cls: "text-green-700" },
          { label: "Rules Configured", value: rules.length, cls: "text-blue-700" },
        ].map((k) => (
          <div key={k.label} className="py-2 px-3">
            <div className={`text-base font-bold ${k.cls}`}>{k.value}</div>
            <div className="text-xs text-gray-400">{k.label}</div>
          </div>
        ))}
      </div>

      {/* Expanded section */}
      {expanded && (
        <div className="border-t p-4 space-y-4 bg-gray-50">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Year-by-year breakdown */}
            <div>
              <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">Expected vs Actual Quarantine by Year</h4>
              <YearDeviationChart batches={stat?.batches ?? []} expectedRate={gt.expected_error_rate_pct} />
            </div>

            {/* Error types */}
            <div>
              <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">
                Injected Error Types ({errorTypes.length})
              </h4>
              {errorTypes.length > 0 ? (
                <div className="flex flex-wrap gap-1.5">
                  {errorTypes.map((e) => (
                    <span key={e} className="px-2 py-1 bg-red-50 text-red-700 border border-red-100 rounded text-xs">
                      {e.replace(/_/g, " ")}
                    </span>
                  ))}
                </div>
              ) : <EmptyState msg="No error types recorded" />}

              <div className="mt-3">
                <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">
                  Rules ({rules.length}: {validateRules.length} validate, {transformRules.length} transform)
                </h4>
                <div className="flex flex-wrap gap-1">
                  {validateRules.map((r) => (
                    <span key={r.id} className="px-2 py-0.5 bg-blue-50 text-blue-700 border border-blue-100 rounded text-xs">
                      ✓ {r.key_name}
                    </span>
                  ))}
                  {transformRules.map((r) => (
                    <span key={r.id} className="px-2 py-0.5 bg-purple-50 text-purple-700 border border-purple-100 rounded text-xs">
                      ⇒ {r.key_name}
                    </span>
                  ))}
                  {rules.length === 0 && <span className="text-xs text-gray-400">No rules associated</span>}
                </div>
              </div>
            </div>
          </div>

          {/* Per-batch deviation table */}
          <div>
            <h4 className="text-xs font-semibold text-gray-600 uppercase mb-2">Per-Batch Status</h4>
            {stat?.batches && stat.batches.length > 0 ? (
              <div className="overflow-x-auto">
                <table className="w-full text-xs border-collapse">
                  <thead>
                    <tr className="bg-white text-gray-500 uppercase tracking-wide text-left">
                      {["Batch", "Year", "Total", "Expected Q", "Actual Q", "Deviation (abs)", "Deviation (%)", "Clean", "Status"].map((h) => (
                        <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {stat.batches
                      .sort((a, b) => (a.batch_year ?? 0) - (b.batch_year ?? 0))
                      .map((b) => {
                        const tot = b.clean_count + b.quarantine_count;
                        const expBQ = Math.round((gt.expected_error_rate_pct / 100) * tot);
                        const { abs, pp, dir } = deviation(b.quarantine_count, expBQ);
                        const statusCls = dir === "on" ? "bg-green-100 text-green-700" : dir === "over" ? "bg-orange-100 text-orange-700" : "bg-red-100 text-red-700";
                        const statusLabel = dir === "on" ? "On target" : dir === "over" ? "Over-quarantined" : "Under-quarantined";
                        return (
                          <tr key={b.batch_id} className="border-b hover:bg-gray-50">
                            <td className="p-2 border text-gray-700">{b.batch_name}</td>
                            <td className="p-2 border text-gray-500">{b.batch_year ?? "—"}</td>
                            <td className="p-2 border text-right">{tot.toLocaleString()}</td>
                            <td className="p-2 border text-right text-gray-400">{expBQ.toLocaleString()}</td>
                            <td className="p-2 border text-right font-medium">{b.quarantine_count.toLocaleString()}</td>
                            <td className="p-2 border text-right">
                              <span className={abs >= 0 ? "text-orange-600" : "text-red-600"}>
                                {abs >= 0 ? "+" : ""}{abs.toLocaleString()}
                              </span>
                            </td>
                            <td className="p-2 border text-right">
                              <span className={abs >= 0 ? "text-orange-600" : "text-red-600"}>
                                {abs >= 0 ? "+" : ""}{pp.toFixed(1)}%
                              </span>
                            </td>
                            <td className="p-2 border text-right text-green-600">{b.clean_count.toLocaleString()}</td>
                            <td className="p-2 border">
                              <span className={`px-1.5 py-0.5 rounded text-xs font-medium ${statusCls}`}>{statusLabel}</span>
                            </td>
                          </tr>
                        );
                      })}
                  </tbody>
                </table>
              </div>
            ) : <EmptyState msg="No batch data" />}
          </div>

          {/* Quarantine deviation summary */}
          <div className="grid grid-cols-2 gap-3 text-xs">
            <div className="bg-white rounded-lg border p-3">
              <div className="font-semibold text-gray-700 mb-1">Quarantine Deviation (overall)</div>
              <div className="flex items-center justify-between">
                <span className="text-gray-500">Expected:</span>
                <span className="font-medium">{expQ.toLocaleString()} ({gt.expected_error_rate_pct}%)</span>
              </div>
              <div className="flex items-center justify-between mt-1">
                <span className="text-gray-500">Actual:</span>
                <span className="font-medium">{actQ.toLocaleString()} ({total > 0 ? ((actQ / total) * 100).toFixed(1) : 0}%)</span>
              </div>
              <div className="flex items-center justify-between mt-2 pt-2 border-t">
                <span className="text-gray-500">Deviation:</span>
                <DeviationBadge actual={actQ} expected={expQ} />
              </div>
            </div>
            <div className="bg-white rounded-lg border p-3">
              <div className="font-semibold text-gray-700 mb-1">Clean Records Deviation</div>
              <div className="flex items-center justify-between">
                <span className="text-gray-500">Expected clean:</span>
                <span className="font-medium">{expClean.toLocaleString()}</span>
              </div>
              <div className="flex items-center justify-between mt-1">
                <span className="text-gray-500">Actual clean:</span>
                <span className="font-medium">{actClean.toLocaleString()}</span>
              </div>
              <div className="flex items-center justify-between mt-2 pt-2 border-t">
                <span className="text-gray-500">Deviation:</span>
                <DeviationBadge actual={actClean} expected={expClean} />
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

// ── Summary overview chart ─────────────────────────────────────────────────────

function DatasetOverviewChart({
  groundTruth, supplierStats,
}: {
  groundTruth: GroundTruth[];
  supplierStats: SupplierStat[];
}) {
  const statMap = Object.fromEntries(supplierStats.map((s) => [s.supplier_code, s]));
  const data = groundTruth.map((gt) => {
    const stat = statMap[gt.supplier_code];
    const total = (stat?.total_clean ?? 0) + (stat?.total_quarantine ?? 0);
    const expQ = Math.round((gt.expected_error_rate_pct / 100) * total);
    return {
      name: gt.supplier_code.split("_")[0],
      "Expected Errors": expQ,
      "Actual Quarantine": stat?.total_quarantine ?? 0,
      "Clean Records": stat?.total_clean ?? 0,
    };
  });
  return (
    <ResponsiveContainer width="100%" height={250}>
      <BarChart data={data} margin={{ top: 8, right: 16, left: 0, bottom: 20 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="name" tick={{ fontSize: 10 }} />
        <YAxis tick={{ fontSize: 10 }} />
        <RTooltip formatter={(v: number) => v.toLocaleString()} />
        <Legend wrapperStyle={{ fontSize: 10 }} />
        <Bar dataKey="Expected Errors" fill="#94A3B8" />
        <Bar dataKey="Actual Quarantine" fill="#F59E0B" />
        <Bar dataKey="Clean Records" fill="#10B981" />
      </BarChart>
    </ResponsiveContainer>
  );
}

function ErrorRateComparisonChart({
  groundTruth, supplierStats,
}: {
  groundTruth: GroundTruth[];
  supplierStats: SupplierStat[];
}) {
  const statMap = Object.fromEntries(supplierStats.map((s) => [s.supplier_code, s]));
  const data = groundTruth.map((gt) => {
    const stat = statMap[gt.supplier_code];
    const total = (stat?.total_clean ?? 0) + (stat?.total_quarantine ?? 0);
    const actPct = total > 0 ? parseFloat(((stat?.total_quarantine ?? 0) / total * 100).toFixed(2)) : 0;
    return {
      name: gt.supplier_code.split("_")[0],
      "Expected Error %": gt.expected_error_rate_pct,
      "Actual Quarantine %": actPct,
    };
  });
  return (
    <ResponsiveContainer width="100%" height={250}>
      <BarChart data={data} margin={{ top: 8, right: 16, left: 0, bottom: 20 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="name" tick={{ fontSize: 10 }} />
        <YAxis tick={{ fontSize: 10 }} unit="%" />
        <RTooltip formatter={(v: number) => `${v}%`} />
        <Legend wrapperStyle={{ fontSize: 10 }} />
        <Bar dataKey="Expected Error %" fill="#94A3B8" />
        <Bar dataKey="Actual Quarantine %" fill="#F59E0B" />
      </BarChart>
    </ResponsiveContainer>
  );
}

// ── Main Page ──────────────────────────────────────────────────────────────────

export default function DataSetDetailsPage() {
  const [loading, setLoading] = useState(false);
  const [groundTruth, setGroundTruth] = useState<GroundTruth[]>([]);
  const [supplierStats, setSupplierStats] = useState<SupplierStat[]>([]);
  const [rules, setRules] = useState<RuleAssoc[]>([]);
  const [supplierIdMap, setSupplierIdMap] = useState<Record<string, number>>({});
  const [filterFormat, setFilterFormat] = useState("all");
  const [expandAll, setExpandAll] = useState(false);

  const fetchAll = useCallback(async () => {
    setLoading(true);
    try {
      const [gtRes, statsRes, rulesRes, suppliersRes] = await Promise.all([
        fetch("/api/bff/dashboard/ground-truth"),
        fetch("/api/bff/dashboard/supplier-stats"),
        fetch("/api/bff/data-processor/supplier-rules"),
        fetch("/api/bff/data-processor/suppliers"),
      ]);
      if (gtRes.ok) setGroundTruth(await gtRes.json());
      if (statsRes.ok) setSupplierStats(await statsRes.json());
      if (rulesRes.ok) setRules(await rulesRes.json());
      if (suppliersRes.ok) {
        const suppliers = await suppliersRes.json();
        const map: Record<string, number> = {};
        for (const s of suppliers) map[s.supplier_code] = s.id;
        setSupplierIdMap(map);
      }
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { fetchAll(); }, [fetchAll]);

  const statMap = Object.fromEntries(supplierStats.map((s) => [s.supplier_code, s]));

  const formats = ["all", ...Array.from(new Set(groundTruth.map((g) => g.file_format)))];
  const filtered = filterFormat === "all" ? groundTruth : groundTruth.filter((g) => g.file_format === filterFormat);

  const totalRecords = supplierStats.reduce((a, s) => a + s.total_clean + s.total_quarantine, 0);
  const totalExpErrors = groundTruth.reduce((a, gt) => {
    const stat = statMap[gt.supplier_code];
    const tot = (stat?.total_clean ?? 0) + (stat?.total_quarantine ?? 0);
    return a + Math.round((gt.expected_error_rate_pct / 100) * tot);
  }, 0);
  const totalActQuar = supplierStats.reduce((a, s) => a + s.total_quarantine, 0);
  const totalClean = supplierStats.reduce((a, s) => a + s.total_clean, 0);
  const overallExpRate = totalRecords > 0 ? ((totalExpErrors / totalRecords) * 100).toFixed(1) : "0.0";
  const overallActRate = totalRecords > 0 ? ((totalActQuar / totalRecords) * 100).toFixed(1) : "0.0";

  return (
    <div className="space-y-5">
      {/* Header */}
      <div className="flex items-center justify-between flex-wrap gap-3">
        <div>
          <h2 className="text-xl font-semibold text-gray-800">Data Set Details</h2>
          <p className="text-sm text-gray-500 mt-0.5">
            Input dataset characteristics, expected error profiles, and deviation from ingestion results
          </p>
        </div>
        <div className="flex items-center gap-3">
          <button onClick={fetchAll} disabled={loading}
            className="px-3 py-1.5 bg-blue-600 text-white text-sm rounded hover:bg-blue-700 disabled:opacity-50">
            {loading ? "Loading…" : "↻ Refresh"}
          </button>
        </div>
      </div>

      {/* Summary KPIs */}
      {loading ? <Skeleton /> : (
        <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
          {[
            { label: "Total Suppliers", value: groundTruth.length, color: "border-blue-400" },
            { label: "Total Records", value: totalRecords.toLocaleString(), color: "border-gray-400" },
            { label: "Expected Errors", value: `${totalExpErrors.toLocaleString()} (${overallExpRate}%)`, color: "border-orange-400" },
            { label: "Actual Quarantine", value: `${totalActQuar.toLocaleString()} (${overallActRate}%)`, color: "border-yellow-400" },
            { label: "Clean Records", value: totalClean.toLocaleString(), color: "border-green-400" },
          ].map((k) => (
            <div key={k.label} className={`bg-white rounded-lg border p-4 border-l-4 ${k.color}`}>
              <div className="text-xs text-gray-500 uppercase tracking-wide">{k.label}</div>
              <div className="text-xl font-bold text-gray-800 mt-1">{k.value}</div>
            </div>
          ))}
        </div>
      )}

      {/* Summary charts */}
      {!loading && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-white border rounded-lg p-4">
            <h3 className="text-sm font-medium text-gray-700 mb-3">Expected Errors vs Actual Quarantine</h3>
            <DatasetOverviewChart groundTruth={groundTruth} supplierStats={supplierStats} />
          </div>
          <div className="bg-white border rounded-lg p-4">
            <h3 className="text-sm font-medium text-gray-700 mb-3">Expected Error % vs Actual Quarantine %</h3>
            <ErrorRateComparisonChart groundTruth={groundTruth} supplierStats={supplierStats} />
          </div>
        </div>
      )}

      {/* Overview table */}
      {!loading && groundTruth.length > 0 && (
        <div className="bg-white border rounded-lg p-4">
          <h3 className="text-sm font-medium text-gray-700 mb-3">Dataset Overview</h3>
          <div className="overflow-x-auto">
            <table className="w-full text-xs border-collapse">
              <thead>
                <tr className="bg-gray-50 text-gray-600 uppercase tracking-wide text-left">
                  {["Supplier", "Format", "Error Risk", "Total Records", "Exp. Errors", "Exp. Clean", "Act. Quarantine", "Act. Clean", "Quar. Deviation", "Error Types", "Rules"].map((h) => (
                    <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {groundTruth.map((gt) => {
                  const stat = statMap[gt.supplier_code];
                  const total = (stat?.total_clean ?? 0) + (stat?.total_quarantine ?? 0);
                  const expQ = Math.round((gt.expected_error_rate_pct / 100) * total);
                  const expC = total - expQ;
                  const actQ = stat?.total_quarantine ?? 0;
                  const actC = stat?.total_clean ?? 0;
                  const supRules = rules.filter((r) => r.supplier_id === supplierIdMap[gt.supplier_code]);
                  const errTypes = parseErrors(gt.error_types);
                  return (
                    <tr key={gt.supplier_code} className="border-b hover:bg-gray-50">
                      <td className="p-2 border font-medium text-gray-700">{gt.supplier_code}</td>
                      <td className="p-2 border"><FormatBadge format={gt.file_format} /></td>
                      <td className="p-2 border"><RiskBadge pct={gt.expected_error_rate_pct} /></td>
                      <td className="p-2 border text-right">{total.toLocaleString()}</td>
                      <td className="p-2 border text-right text-gray-500">{expQ.toLocaleString()} ({gt.expected_error_rate_pct}%)</td>
                      <td className="p-2 border text-right text-blue-500">{expC.toLocaleString()}</td>
                      <td className="p-2 border text-right text-orange-600">{actQ.toLocaleString()}</td>
                      <td className="p-2 border text-right text-green-600">{actC.toLocaleString()}</td>
                      <td className="p-2 border"><DeviationBadge actual={actQ} expected={expQ} /></td>
                      <td className="p-2 border text-xs text-gray-500 max-w-xs" title={errTypes.join(", ")}>
                        {errTypes.slice(0, 2).map((e) => e.replace(/_/g, " ")).join(", ")}
                        {errTypes.length > 2 && ` +${errTypes.length - 2}`}
                      </td>
                      <td className="p-2 border text-right">{supRules.length}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Filter + expand controls */}
      {!loading && (
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <span className="text-sm text-gray-600">Filter by format:</span>
            <div className="flex gap-1">
              {formats.map((f) => (
                <button key={f} onClick={() => setFilterFormat(f)}
                  className={`px-3 py-1 text-xs rounded border transition-colors ${filterFormat === f ? "bg-blue-600 text-white border-blue-600" : "bg-white text-gray-600 border-gray-300 hover:bg-gray-50"}`}>
                  {f === "all" ? "All" : f}
                </button>
              ))}
            </div>
          </div>
          <button onClick={() => setExpandAll(!expandAll)}
            className="px-3 py-1.5 text-sm border rounded hover:bg-gray-50 text-gray-600">
            {expandAll ? "Collapse All" : "Expand All"}
          </button>
        </div>
      )}

      {/* Supplier cards */}
      {loading ? (
        <div className="space-y-3"><Skeleton /><Skeleton /><Skeleton /></div>
      ) : (
        <div className="space-y-3">
          {filtered.map((gt) => (
            <SupplierCard
              key={gt.supplier_code}
              gt={gt}
              stat={statMap[gt.supplier_code]}
              rules={rules.filter((r) => r.supplier_id === supplierIdMap[gt.supplier_code])}
            />
          ))}
          {filtered.length === 0 && <EmptyState msg="No datasets match the filter" />}
        </div>
      )}
    </div>
  );
}
