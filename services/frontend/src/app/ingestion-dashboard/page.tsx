"use client";
import { useState, useEffect, useCallback } from "react";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
  LineChart, Line,
} from "recharts";
import PieChart from "@/components/charts/PieChart";

// ── Types ───────────────────────────────────────────────────────────────────

interface SupplierSummary {
  supplier_code: string;
  batches: number;
  records_published: number;
  clean_count?: number;
  quarantine_count?: number;
  status: string;
  fiscal_years?: number[];
}

interface DashboardSummary {
  total_companies: number;
  total_records_published: number;
  total_batches: number;
  suppliers: SupplierSummary[];
}

interface TimelineEntry {
  supplier_code: string;
  fiscal_year: number;
  record_count: number;
}

interface AuditStep {
  step_name: string;
  duration_ms: number | null;
  records_in: number | null;
  records_out: number | null;
  step_status: string;
}

interface AuditBatch {
  supplier_batch_id: number;
  version_id: number;
  profile_name: string;
  supplier_code?: string;
  batch_year?: number;
  steps: AuditStep[];
  total_duration_ms: number;
}

// ── Constants ───────────────────────────────────────────────────────────────

const SUPPLIER_COLORS: Record<string, string> = {
  quantfeed: "#3B82F6",
  northstar: "#10B981",
  eurometrics: "#F59E0B",
  asialink: "#8B5CF6",
  premium_fundamentals: "#EF4444",
  emerging_edge: "#06B6D4",
  alpha_reports: "#F97316",
  snapshotdb: "#6B7280",
};

const YEAR_COLORS = ["#3B82F6", "#10B981", "#F59E0B", "#8B5CF6", "#EF4444", "#06B6D4", "#F97316"];
const YEARS = [2018, 2019, 2020, 2021, 2022, 2023, 2024];
const PROFILES = ["phase1", "default"];
const EMPTY_MSG = "No data yet — run scripts/feed_pipeline.py --profile phase1 to populate";

function getColor(supplier: string, index: number): string {
  return SUPPLIER_COLORS[supplier] ?? YEAR_COLORS[index % YEAR_COLORS.length];
}

// ── KPI Card ────────────────────────────────────────────────────────────────

function KpiCard({ label, value, sub }: { label: string; value: string | number; sub?: string }) {
  return (
    <div className="bg-white rounded-lg border p-4 flex flex-col gap-1">
      <span className="text-xs text-gray-500 uppercase tracking-wide">{label}</span>
      <span className="text-2xl font-bold text-gray-800">{value}</span>
      {sub && <span className="text-xs text-gray-400">{sub}</span>}
    </div>
  );
}

// ── Empty/Loading placeholders ───────────────────────────────────────────────

function Skeleton() {
  return <div className="animate-pulse bg-gray-200 rounded h-48 w-full" />;
}

function EmptyChart() {
  return (
    <div className="flex items-center justify-center h-48 text-sm text-gray-400 bg-gray-50 rounded border border-dashed">
      {EMPTY_MSG}
    </div>
  );
}

// ── Stacked Bar Chart: records by supplier × year ───────────────────────────

function SupplierYearBarChart({ timeline }: { timeline: TimelineEntry[] }) {
  if (!timeline.length) return <EmptyChart />;

  const supplierSet = Array.from(new Set(timeline.map((t) => t.supplier_code)));
  const bySupplier: Record<string, Record<number, number>> = {};
  for (const entry of timeline) {
    if (!bySupplier[entry.supplier_code]) bySupplier[entry.supplier_code] = {};
    bySupplier[entry.supplier_code][entry.fiscal_year] = entry.record_count;
  }
  const data = supplierSet.map((s) => {
    const row: Record<string, string | number> = { supplier: s };
    for (const y of YEARS) row[y] = bySupplier[s]?.[y] ?? 0;
    return row;
  });

  return (
    <ResponsiveContainer width="100%" height={280}>
      <BarChart data={data} margin={{ top: 8, right: 16, left: 0, bottom: 40 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="supplier" tick={{ fontSize: 11 }} angle={-25} textAnchor="end" interval={0} />
        <YAxis tick={{ fontSize: 11 }} />
        <Tooltip />
        <Legend wrapperStyle={{ fontSize: 11 }} />
        {YEARS.map((y, i) => (
          <Bar key={y} dataKey={y} stackId="a" fill={YEAR_COLORS[i]} name={String(y)} />
        ))}
      </BarChart>
    </ResponsiveContainer>
  );
}

// ── Line Chart: total records per fiscal year per supplier ───────────────────

function TimelineLineChart({ timeline, suppliers }: { timeline: TimelineEntry[]; suppliers: string[] }) {
  if (!timeline.length) return <EmptyChart />;

  const yearMap: Record<number, Record<string, number>> = {};
  for (const entry of timeline) {
    if (!yearMap[entry.fiscal_year]) yearMap[entry.fiscal_year] = {};
    yearMap[entry.fiscal_year][entry.supplier_code] = entry.record_count;
  }
  const years = Array.from(new Set(timeline.map((t) => t.fiscal_year))).sort();
  const data = years.map((y) => ({ year: y, ...yearMap[y] }));

  return (
    <ResponsiveContainer width="100%" height={260}>
      <LineChart data={data} margin={{ top: 8, right: 16, left: 0, bottom: 8 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="year" tick={{ fontSize: 11 }} />
        <YAxis tick={{ fontSize: 11 }} />
        <Tooltip />
        <Legend wrapperStyle={{ fontSize: 11 }} />
        {suppliers.map((s, i) => (
          <Line
            key={s}
            type="monotone"
            dataKey={s}
            stroke={getColor(s, i)}
            dot={false}
            strokeWidth={2}
            name={s}
          />
        ))}
      </LineChart>
    </ResponsiveContainer>
  );
}

// ── Audit Step Timing Table ──────────────────────────────────────────────────

function getStep(steps: AuditStep[], name: string): number | null {
  return steps.find((s) => s.step_name.toUpperCase() === name.toUpperCase())?.duration_ms ?? null;
}

function ms(v: number | null): string {
  return v !== null ? v.toLocaleString() : "—";
}

function AuditTable({ audits }: { audits: AuditBatch[] }) {
  if (!audits.length) {
    return (
      <p className="text-sm text-gray-400 bg-gray-50 border border-dashed rounded p-4">{EMPTY_MSG}</p>
    );
  }
  return (
    <div className="overflow-x-auto">
      <table className="w-full text-xs border-collapse">
        <thead>
          <tr className="bg-gray-50 text-left text-gray-600 uppercase tracking-wide">
            {["Supplier", "Batch Year", "CSV Download (ms)", "Table Create (ms)", "Raw Insert (ms)", "Validate/Transform (ms)", "Output Store (ms)", "Total (ms)", "Status"].map((h) => (
              <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {audits.map((a) => {
            const ok = a.steps.every((s) => s.step_status === "COMPLETED");
            return (
              <tr key={`${a.supplier_batch_id}-${a.version_id}`} className="hover:bg-gray-50 border-b">
                <td className="p-2 border font-medium text-gray-700">{a.supplier_code ?? a.supplier_batch_id}</td>
                <td className="p-2 border text-gray-600">{a.batch_year ?? "—"}</td>
                <td className="p-2 border text-right">{ms(getStep(a.steps, "csv_download"))}</td>
                <td className="p-2 border text-right">{ms(getStep(a.steps, "table_create"))}</td>
                <td className="p-2 border text-right">{ms(getStep(a.steps, "raw_insert"))}</td>
                <td className="p-2 border text-right">{ms(getStep(a.steps, "validate_transform"))}</td>
                <td className="p-2 border text-right">{ms(getStep(a.steps, "output_store"))}</td>
                <td className="p-2 border text-right font-semibold">{a.total_duration_ms.toLocaleString()}</td>
                <td className="p-2 border text-center">
                  <span className={`px-2 py-0.5 rounded text-xs font-medium ${ok ? "bg-green-100 text-green-700" : "bg-red-100 text-red-700"}`}>
                    {ok ? "OK" : "ERR"}
                  </span>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

// ── Supplier Detail Table ────────────────────────────────────────────────────

function SupplierTable({ suppliers }: { suppliers: SupplierSummary[] }) {
  const [sortCol, setSortCol] = useState<keyof SupplierSummary>("supplier_code");
  const [sortDir, setSortDir] = useState<"asc" | "desc">("asc");

  if (!suppliers.length) {
    return <p className="text-sm text-gray-400 bg-gray-50 border border-dashed rounded p-4">{EMPTY_MSG}</p>;
  }

  function toggle(col: keyof SupplierSummary) {
    if (sortCol === col) setSortDir((d) => (d === "asc" ? "desc" : "asc"));
    else { setSortCol(col); setSortDir("asc"); }
  }

  const sorted = [...suppliers].sort((a, b) => {
    const av = a[sortCol] ?? 0;
    const bv = b[sortCol] ?? 0;
    const cmp = av < bv ? -1 : av > bv ? 1 : 0;
    return sortDir === "asc" ? cmp : -cmp;
  });

  function Th({ col, label }: { col: keyof SupplierSummary; label: string }) {
    const active = sortCol === col;
    return (
      <th
        className="p-2 border cursor-pointer select-none hover:bg-gray-100 whitespace-nowrap"
        onClick={() => toggle(col)}
      >
        {label} {active ? (sortDir === "asc" ? "▲" : "▼") : ""}
      </th>
    );
  }

  return (
    <div className="overflow-x-auto">
      <table className="w-full text-sm border-collapse">
        <thead>
          <tr className="bg-gray-50 text-left text-xs text-gray-600 uppercase tracking-wide">
            <Th col="supplier_code" label="Supplier" />
            <Th col="status" label="Status" />
            <Th col="batches" label="Batches" />
            <Th col="records_published" label="Records Published" />
            <th className="p-2 border">Clean %</th>
            <th className="p-2 border">Fiscal Years Covered</th>
          </tr>
        </thead>
        <tbody>
          {sorted.map((s) => {
            const total = (s.clean_count ?? 0) + (s.quarantine_count ?? 0);
            const cleanPct = total > 0 ? (((s.clean_count ?? 0) / total) * 100).toFixed(1) + "%" : "—";
            const years = s.fiscal_years?.join(", ") ?? "—";
            return (
              <tr key={s.supplier_code} className="hover:bg-gray-50 border-b">
                <td className="p-2 border font-medium text-gray-700">{s.supplier_code}</td>
                <td className="p-2 border">
                  <span className={`px-2 py-0.5 rounded text-xs font-medium ${s.status === "ACTIVE" ? "bg-green-100 text-green-700" : "bg-gray-100 text-gray-500"}`}>
                    {s.status}
                  </span>
                </td>
                <td className="p-2 border text-right">{s.batches}</td>
                <td className="p-2 border text-right">{s.records_published.toLocaleString()}</td>
                <td className="p-2 border text-right">{cleanPct}</td>
                <td className="p-2 border text-gray-600">{years}</td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

// ── Main Page ────────────────────────────────────────────────────────────────

export default function IngestionDashboardPage() {
  const [profile, setProfile] = useState("phase1");
  const [loading, setLoading] = useState(false);

  const [summary, setSummary] = useState<DashboardSummary>({
    total_companies: 0, total_records_published: 0, total_batches: 0, suppliers: [],
  });
  const [timeline, setTimeline] = useState<TimelineEntry[]>([]);
  const [audits, setAudits] = useState<AuditBatch[]>([]);
  const [selectedSupplier, setSelectedSupplier] = useState("all");

  const fetchAll = useCallback(async (p: string) => {
    setLoading(true);
    try {
      const [sumRes, tlRes, auditRes] = await Promise.all([
        fetch(`/api/bff/dashboard/summary?profile=${p}`),
        fetch(`/api/bff/dashboard/timeline?profile=${p}`),
        fetch(`/api/bff/dashboard/audit?profile=${p}`),
      ]);
      if (sumRes.ok) setSummary(await sumRes.json());
      if (tlRes.ok) setTimeline(await tlRes.json());
      if (auditRes.ok) setAudits(await auditRes.json());
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { fetchAll(profile); }, [profile, fetchAll]);

  const supplierCodes = summary.suppliers.map((s) => s.supplier_code);
  const successRate = summary.total_batches > 0
    ? ((summary.suppliers.filter((s) => s.status === "ACTIVE").length / summary.total_companies) * 100).toFixed(1) + "%"
    : "—";

  // Pie data: total clean vs quarantine
  const totalClean = summary.suppliers.reduce((acc, s) => acc + (s.clean_count ?? 0), 0);
  const totalQuar = summary.suppliers.reduce((acc, s) => acc + (s.quarantine_count ?? 0), 0);
  const pieData = (totalClean + totalQuar) > 0
    ? [{ name: "Clean", value: totalClean }, { name: "Quarantine", value: totalQuar }]
    : [];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between flex-wrap gap-3">
        <h2 className="text-xl font-semibold text-gray-800">Ingestion Summary Dashboard</h2>
        <div className="flex items-center gap-3">
          <label className="text-sm text-gray-600">Profile:</label>
          <select
            value={profile}
            onChange={(e) => setProfile(e.target.value)}
            className="border rounded px-3 py-1.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            {PROFILES.map((p) => <option key={p}>{p}</option>)}
          </select>
          <button
            onClick={() => fetchAll(profile)}
            disabled={loading}
            className="px-3 py-1.5 bg-blue-600 text-white text-sm rounded hover:bg-blue-700 disabled:opacity-50"
          >
            {loading ? (
              <span className="flex items-center gap-1">
                <span className="inline-block w-3 h-3 border-2 border-white border-t-transparent rounded-full animate-spin" />
                Loading
              </span>
            ) : "↻ Refresh"}
          </button>
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <KpiCard label="Total Companies" value={summary.total_companies} />
        <KpiCard label="Total Records Published" value={summary.total_records_published.toLocaleString()} />
        <KpiCard label="Total Batches" value={summary.total_batches} />
        <KpiCard label="Success Rate" value={successRate} sub="Active suppliers" />
      </div>

      {/* Charts Row */}
      <div className="flex gap-4 flex-col md:flex-row">
        <div className="bg-white rounded-lg border p-4 md:w-[60%]">
          <h3 className="text-sm font-medium text-gray-700 mb-3">Records by Supplier and Year</h3>
          {loading ? <Skeleton /> : <SupplierYearBarChart timeline={timeline} />}
        </div>
        <div className="bg-white rounded-lg border p-4 md:w-[40%]">
          <h3 className="text-sm font-medium text-gray-700 mb-3">Clean vs Quarantine</h3>
          {loading ? <Skeleton /> : (
            pieData.length
              ? <PieChart data={pieData} />
              : <EmptyChart />
          )}
        </div>
      </div>

      {/* Timeline Chart */}
      <div className="bg-white rounded-lg border p-4">
        <h3 className="text-sm font-medium text-gray-700 mb-3">Records Published per Fiscal Year (per Supplier)</h3>
        {loading ? <Skeleton /> : <TimelineLineChart timeline={timeline} suppliers={supplierCodes} />}
      </div>

      {/* Step Timing Table */}
      <div className="bg-white rounded-lg border p-4">
        <h3 className="text-sm font-medium text-gray-700 mb-3">Step Timing Audit</h3>
        {loading ? <Skeleton /> : <AuditTable audits={audits} />}
      </div>

      {/* Supplier Detail Table */}
      <div className="bg-white rounded-lg border p-4">
        <div className="flex items-center justify-between mb-3 flex-wrap gap-2">
          <h3 className="text-sm font-medium text-gray-700">Supplier Detail</h3>
          <select
            value={selectedSupplier}
            onChange={(e) => setSelectedSupplier(e.target.value)}
            className="border rounded px-3 py-1 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="all">All Suppliers</option>
            {supplierCodes.map((s) => <option key={s} value={s}>{s}</option>)}
          </select>
        </div>
        {loading ? <Skeleton /> : (
          <SupplierTable
            suppliers={selectedSupplier === "all"
              ? summary.suppliers
              : summary.suppliers.filter((s) => s.supplier_code === selectedSupplier)}
          />
        )}
      </div>
    </div>
  );
}
