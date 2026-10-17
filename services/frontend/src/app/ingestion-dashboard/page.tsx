"use client";
import { useState, useEffect, useCallback, useRef } from "react";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip as RTooltip, Legend, ResponsiveContainer,
  LineChart, Line, PieChart as RPieChart, Pie, Cell,
} from "recharts";

// ── Types ──────────────────────────────────────────────────────────────────────

interface SupplierSummary {
  supplier_code: string;
  batches: number;
  records_published: number;
  status: string;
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
  ai_model?: string | null;
  communication_pattern?: string | null;
  batches: BatchStat[];
}

interface GroundTruth {
  supplier_code: string;
  file_format: string;
  expected_error_rate_pct: number;
  error_types: string[] | string;
  description: string;
}

interface AccuracyRow {
  supplier_code: string;
  file_format: string;
  total: number;
  expected_errors: number;
  expected_clean: number;
  actual_clean: number;
  actual_quarantine: number;
  tp: number;
  tn: number;
  fp: number;
  fn: number;
  weighted_accuracy: number;
  simple_accuracy: number;
  expected_error_rate_pct: number;
  error_types: string[];
}

interface RuleAssoc {
  id: number;
  supplier_id: number;
  type: "VALIDATE" | "TRANSFORM";
  key_name: string;
  is_active: boolean;
  params: { field_name: string; type: string }[];
}

// ── Constants ──────────────────────────────────────────────────────────────────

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
const PROFILES = ["phase3", "phase2", "phase1", "default"];

// Combo supplier codes are `<base>_<model>_<pattern>`. Ground truth is keyed by the
// base supplier, so strip the model+pattern suffix to join them.
const MODEL_CODES = ["gptoss120", "gptoss", "qwen", "ollama", "claude"];
const PATTERN_CODES = ["pipeline", "planner", "p2p"];

function baseSupplierCode(code: string): string {
  const parts = code.split("_");
  const pat = parts[parts.length - 1];
  const mod = parts[parts.length - 2];
  if (PATTERN_CODES.includes(pat) && MODEL_CODES.includes(mod)) {
    return parts.slice(0, -2).join("_");
  }
  return code;
}

function getSupplierColor(s: string, i: number) {
  return SUPPLIER_COLORS[baseSupplierCode(s)] ?? SUPPLIER_COLORS[s] ?? YEAR_COLORS[i % YEAR_COLORS.length];
}

// ── Accuracy calculation ───────────────────────────────────────────────────────

function calcAccuracy(gt: GroundTruth, stat: SupplierStat): AccuracyRow {
  const errTypes: string[] = typeof gt.error_types === "string"
    ? JSON.parse(gt.error_types)
    : (gt.error_types ?? []);
  const total = stat.total_clean + stat.total_quarantine;
  const expected_errors = Math.round((gt.expected_error_rate_pct / 100) * total);
  const expected_clean = total - expected_errors;

  const tp = Math.min(stat.total_quarantine, expected_errors);
  const fp = Math.max(0, stat.total_quarantine - expected_errors);
  const fn = Math.max(0, expected_errors - stat.total_quarantine);
  const tn = Math.max(0, expected_clean - fp);

  const numerator = tp + tn;
  const denominator = tp + tn + 2 * fn + fp;
  const weighted_accuracy = denominator > 0 ? (numerator / denominator) * 100 : 0;
  const simple_accuracy = total > 0 ? ((tp + tn) / total) * 100 : 0;

  return {
    supplier_code: gt.supplier_code, file_format: gt.file_format,
    total, expected_errors, expected_clean,
    actual_clean: stat.total_clean, actual_quarantine: stat.total_quarantine,
    tp, tn, fp, fn, weighted_accuracy, simple_accuracy,
    expected_error_rate_pct: gt.expected_error_rate_pct, error_types: errTypes,
  };
}

// ── Small reusable components ──────────────────────────────────────────────────

function KpiCard({ label, value, sub, borderColor }: {
  label: string | JSX.Element; value: string | number; sub?: string; borderColor?: string;
}) {
  return (
    <div className={`bg-white rounded-lg border p-4 flex flex-col gap-1 ${borderColor ? `border-l-4 ${borderColor}` : ""}`}>
      <span className="text-xs text-gray-500 uppercase tracking-wide">{label}</span>
      <span className="text-2xl font-bold text-gray-800">{value}</span>
      {sub && <span className="text-xs text-gray-400">{sub}</span>}
    </div>
  );
}

function Skeleton() {
  return <div className="animate-pulse bg-gray-200 rounded h-48 w-full" />;
}

function EmptyState({ msg }: { msg?: string }) {
  return (
    <div className="flex items-center justify-center h-32 text-sm text-gray-400 bg-gray-50 rounded border border-dashed">
      {msg ?? "No data yet"}
    </div>
  );
}

function AccuracyTooltip() {
  const [show, setShow] = useState(false);
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    function h(e: MouseEvent) {
      if (ref.current && !ref.current.contains(e.target as Node)) setShow(false);
    }
    document.addEventListener("mousedown", h);
    return () => document.removeEventListener("mousedown", h);
  }, []);
  return (
    <div ref={ref} className="relative inline-block ml-1">
      <button onClick={() => setShow(!show)}
        className="w-4 h-4 rounded-full bg-gray-400 text-white text-xs flex items-center justify-center hover:bg-gray-600">
        ?
      </button>
      {show && (
        <div className="absolute z-50 bg-white border rounded shadow-lg p-3 text-xs w-72 left-5 top-0">
          <p className="font-semibold mb-1">Weighted Accuracy Formula</p>
          <code className="block bg-gray-100 px-1 py-0.5 rounded mb-2">
            (TP + TN) / (TP + TN + 2×FN + FP) × 100
          </code>
          <ul className="space-y-1 text-gray-600">
            <li><span className="text-green-600 font-medium">TP</span> — erroneous correctly quarantined ✓</li>
            <li><span className="text-blue-600 font-medium">TN</span> — clean correctly passed ✓</li>
            <li><span className="text-red-600 font-medium">FN ×2</span> — missed errors → slipped to clean ✗✗</li>
            <li><span className="text-orange-600 font-medium">FP ×1</span> — clean over-quarantined ✗</li>
          </ul>
          <p className="text-gray-500 mt-2 text-xs">FN penalised 2× — bad data passing is worse than over-caution.</p>
        </div>
      )}
    </div>
  );
}

function AccuracyBadge({ pct }: { pct: number }) {
  const cls = pct >= 80 ? "bg-green-100 text-green-700" : pct >= 60 ? "bg-yellow-100 text-yellow-700" : "bg-red-100 text-red-700";
  return <span className={`px-2 py-0.5 rounded text-xs font-semibold ${cls}`}>{pct.toFixed(1)}%</span>;
}

// ── Charts ─────────────────────────────────────────────────────────────────────

function CleanVsQuarantinePie({ stats }: { stats: SupplierStat[] }) {
  const totalClean = stats.reduce((a, s) => a + s.total_clean, 0);
  const totalQuar = stats.reduce((a, s) => a + s.total_quarantine, 0);
  if (!totalClean && !totalQuar) return <EmptyState msg="No processing data" />;
  const data = [{ name: "Clean", value: totalClean }, { name: "Quarantine", value: totalQuar }];
  const COLORS = ["#10B981", "#F59E0B"];
  return (
    <ResponsiveContainer width="100%" height={180}>
      <RPieChart>
        <Pie data={data} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={70}
          label={({ name, percent }) => `${name} ${(percent * 100).toFixed(1)}%`} labelLine={false}>
          {data.map((_, i) => <Cell key={i} fill={COLORS[i]} />)}
        </Pie>
        <RTooltip formatter={(v: number) => v.toLocaleString()} />
      </RPieChart>
    </ResponsiveContainer>
  );
}

function SupplierYearBarChart({ timeline }: { timeline: TimelineEntry[] }) {
  if (!timeline.length) return <EmptyState />;
  const suppliers = Array.from(new Set(timeline.map((t) => t.supplier_code)));
  const byS: Record<string, Record<number, number>> = {};
  for (const e of timeline) {
    if (!byS[e.supplier_code]) byS[e.supplier_code] = {};
    byS[e.supplier_code][e.fiscal_year] = e.record_count;
  }
  const data = suppliers.map((s) => {
    const row: Record<string, string | number> = { supplier: s };
    for (const y of YEARS) row[y] = byS[s]?.[y] ?? 0;
    return row;
  });
  return (
    <ResponsiveContainer width="100%" height={250}>
      <BarChart data={data} margin={{ top: 8, right: 16, left: 0, bottom: 40 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="supplier" tick={{ fontSize: 9 }} angle={-25} textAnchor="end" interval={0} />
        <YAxis tick={{ fontSize: 9 }} />
        <RTooltip />
        <Legend wrapperStyle={{ fontSize: 9 }} />
        {YEARS.map((y, i) => <Bar key={y} dataKey={y} stackId="a" fill={YEAR_COLORS[i]} name={String(y)} />)}
      </BarChart>
    </ResponsiveContainer>
  );
}

function PerSupplierCleanQChart({ stats }: { stats: SupplierStat[] }) {
  if (!stats.length) return <EmptyState />;
  const data = stats.map((s) => ({
    name: s.supplier_code.split("_")[0],
    Clean: s.total_clean,
    Quarantine: s.total_quarantine,
  }));
  return (
    <ResponsiveContainer width="100%" height={220}>
      <BarChart data={data} margin={{ top: 8, right: 8, left: 0, bottom: 20 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="name" tick={{ fontSize: 9 }} />
        <YAxis tick={{ fontSize: 9 }} />
        <RTooltip formatter={(v: number) => v.toLocaleString()} />
        <Legend wrapperStyle={{ fontSize: 9 }} />
        <Bar dataKey="Clean" fill="#10B981" />
        <Bar dataKey="Quarantine" fill="#F59E0B" />
      </BarChart>
    </ResponsiveContainer>
  );
}

function TimelineLineChart({ timeline, suppliers }: { timeline: TimelineEntry[]; suppliers: string[] }) {
  if (!timeline.length) return <EmptyState />;
  const yearMap: Record<number, Record<string, number>> = {};
  for (const e of timeline) {
    if (!yearMap[e.fiscal_year]) yearMap[e.fiscal_year] = {};
    yearMap[e.fiscal_year][e.supplier_code] = e.record_count;
  }
  const years = Array.from(new Set(timeline.map((t) => t.fiscal_year))).sort();
  const data = years.map((y) => ({ year: y, ...yearMap[y] }));
  return (
    <ResponsiveContainer width="100%" height={220}>
      <LineChart data={data} margin={{ top: 8, right: 16, left: 0, bottom: 8 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="year" tick={{ fontSize: 9 }} />
        <YAxis tick={{ fontSize: 9 }} />
        <RTooltip />
        <Legend wrapperStyle={{ fontSize: 9 }} />
        {suppliers.map((s, i) => (
          <Line key={s} type="monotone" dataKey={s} stroke={getSupplierColor(s, i)} dot={false} strokeWidth={2} />
        ))}
      </LineChart>
    </ResponsiveContainer>
  );
}

function PerBatchTPFNChart({
  supplierStats, groundTruth,
}: {
  supplierStats: SupplierStat[];
  groundTruth: GroundTruth[];
}) {
  const gtMap = Object.fromEntries(groundTruth.map((g) => [g.supplier_code, g]));
  const data: { label: string; TP: number; TN: number; FP: number; FN: number }[] = [];

  for (const stat of supplierStats) {
    const gt = gtMap[baseSupplierCode(stat.supplier_code)];
    if (!gt) continue;
    for (const b of stat.batches.sort((a, c) => (a.batch_year ?? 0) - (c.batch_year ?? 0))) {
      const total = b.clean_count + b.quarantine_count;
      if (total === 0) continue;
      const expErrors = Math.round((gt.expected_error_rate_pct / 100) * total);
      const tp = Math.min(b.quarantine_count, expErrors);
      const fp = Math.max(0, b.quarantine_count - expErrors);
      const fn = Math.max(0, expErrors - b.quarantine_count);
      const tn = Math.max(0, (total - expErrors) - fp);
      const short = stat.supplier_code.split("_")[0].slice(0, 6);
      data.push({ label: `${short}_${b.batch_year ?? "?"}`, TP: tp, TN: tn, FP: fp, FN: fn });
    }
  }

  if (!data.length) return <EmptyState />;
  return (
    <ResponsiveContainer width="100%" height={220}>
      <BarChart data={data} margin={{ top: 8, right: 8, left: 0, bottom: 40 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="label" tick={{ fontSize: 7 }} angle={-40} textAnchor="end" interval={0} />
        <YAxis tick={{ fontSize: 9 }} />
        <RTooltip formatter={(v: number) => v.toLocaleString()} />
        <Legend wrapperStyle={{ fontSize: 9 }} />
        <Bar dataKey="TP" fill="#10B981" stackId="a" name="TP (correct quarantine)" />
        <Bar dataKey="TN" fill="#3B82F6" stackId="a" name="TN (correct clean)" />
        <Bar dataKey="FP" fill="#F59E0B" stackId="a" name="FP (over-quarantined)" />
        <Bar dataKey="FN" fill="#EF4444" stackId="a" name="FN (missed errors)" />
      </BarChart>
    </ResponsiveContainer>
  );
}

function AccuracyBarChart({ rows }: { rows: AccuracyRow[] }) {
  if (!rows.length) return <EmptyState />;
  const data = rows.map((r) => ({
    name: r.supplier_code.split("_")[0],
    "Weighted Acc": parseFloat(r.weighted_accuracy.toFixed(1)),
    "Simple Acc": parseFloat(r.simple_accuracy.toFixed(1)),
  }));
  return (
    <ResponsiveContainer width="100%" height={250}>
      <BarChart data={data} margin={{ top: 8, right: 16, left: 0, bottom: 30 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="name" tick={{ fontSize: 9 }} angle={-20} textAnchor="end" interval={0} />
        <YAxis domain={[0, 100]} tick={{ fontSize: 9 }} unit="%" />
        <RTooltip formatter={(v: number) => `${v.toFixed(1)}%`} />
        <Legend wrapperStyle={{ fontSize: 9 }} />
        <Bar dataKey="Weighted Acc" fill="#3B82F6" radius={[2, 2, 0, 0]} />
        <Bar dataKey="Simple Acc" fill="#10B981" radius={[2, 2, 0, 0]} />
      </BarChart>
    </ResponsiveContainer>
  );
}

function TPFNBreakdownChart({ rows }: { rows: AccuracyRow[] }) {
  if (!rows.length) return <EmptyState />;
  const data = rows.map((r) => ({
    name: r.supplier_code.split("_")[0],
    TP: r.tp,
    TN: r.tn,
    FP: r.fp,
    FN: r.fn,
  }));
  return (
    <ResponsiveContainer width="100%" height={250}>
      <BarChart data={data} margin={{ top: 8, right: 8, left: 0, bottom: 20 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="name" tick={{ fontSize: 9 }} />
        <YAxis tick={{ fontSize: 9 }} />
        <RTooltip formatter={(v: number) => v.toLocaleString()} />
        <Legend wrapperStyle={{ fontSize: 9 }} />
        <Bar dataKey="TP" fill="#10B981" stackId="a" name="TP (correct quarantine)" />
        <Bar dataKey="TN" fill="#3B82F6" stackId="a" name="TN (correct clean)" />
        <Bar dataKey="FP" fill="#F59E0B" stackId="a" name="FP (over-quarantined)" />
        <Bar dataKey="FN" fill="#EF4444" stackId="a" name="FN (missed errors)" />
      </BarChart>
    </ResponsiveContainer>
  );
}

// ── Audit Table ────────────────────────────────────────────────────────────────

function getStepMs(steps: AuditStep[], name: string): number | null {
  return steps.find((s) => s.step_name.toLowerCase() === name.toLowerCase())?.duration_ms ?? null;
}

function fmtMs(v: number | null): string {
  return v !== null ? v.toLocaleString() : "—";
}

function batchStatus(steps: AuditStep[]): { label: string; cls: string } {
  if (!steps.length) return { label: "NO DATA", cls: "bg-gray-100 text-gray-500" };
  if (steps.some((s) => s.step_status === "FAILED")) return { label: "FAILED", cls: "bg-red-100 text-red-700" };
  if (steps.every((s) => s.step_status === "COMPLETED")) return { label: "COMPLETED", cls: "bg-green-100 text-green-700" };
  return { label: "PARTIAL", cls: "bg-yellow-100 text-yellow-700" };
}

function AuditTable({ audits }: { audits: AuditBatch[] }) {
  if (!audits.length) return <EmptyState msg="No audit data — process a batch first" />;
  return (
    <div className="overflow-x-auto">
      <table className="w-full text-xs border-collapse">
        <thead>
          <tr className="bg-gray-50 text-left text-gray-600 uppercase tracking-wide">
            {["Supplier", "Year", "CSV Download", "Table Create", "Raw Insert", "Validate/Transform", "Output Store", "Total (ms)", "Status"].map((h) => (
              <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {audits.map((a) => {
            const { label, cls } = batchStatus(a.steps);
            return (
              <tr key={`${a.supplier_batch_id}-${a.version_id}`} className="hover:bg-gray-50 border-b">
                <td className="p-2 border font-medium text-gray-700">{a.supplier_code ?? `batch-${a.supplier_batch_id}`}</td>
                <td className="p-2 border text-gray-600">{a.batch_year ?? "—"}</td>
                <td className="p-2 border text-right">{fmtMs(getStepMs(a.steps, "csv_download"))}</td>
                <td className="p-2 border text-right">{fmtMs(getStepMs(a.steps, "table_create"))}</td>
                <td className="p-2 border text-right">{fmtMs(getStepMs(a.steps, "raw_insert"))}</td>
                <td className="p-2 border text-right">{fmtMs(getStepMs(a.steps, "validate_transform"))}</td>
                <td className="p-2 border text-right">{fmtMs(getStepMs(a.steps, "output_store"))}</td>
                <td className="p-2 border text-right font-semibold">{a.total_duration_ms.toLocaleString()}</td>
                <td className="p-2 border text-center">
                  <span className={`px-2 py-0.5 rounded text-xs font-medium ${cls}`}>{label}</span>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

// ── Supplier Detail Table ──────────────────────────────────────────────────────

function SupplierDetailTable({ stats, groundTruth, accuracyRows, onSelect }: {
  stats: SupplierStat[];
  groundTruth: GroundTruth[];
  accuracyRows: AccuracyRow[];
  onSelect: (s: string) => void;
}) {
  const [sortCol, setSortCol] = useState("supplier_code");
  const [sortDir, setSortDir] = useState<"asc" | "desc">("asc");

  const gtMap = Object.fromEntries(groundTruth.map((g) => [g.supplier_code, g]));
  const accMap = Object.fromEntries(accuracyRows.map((r) => [r.supplier_code, r]));

  const merged = stats.map((s) => ({ ...s, gt: gtMap[baseSupplierCode(s.supplier_code)], acc: accMap[s.supplier_code] }));

  function toggle(col: string) {
    if (sortCol === col) setSortDir((d) => (d === "asc" ? "desc" : "asc"));
    else { setSortCol(col); setSortDir("asc"); }
  }

  const sorted = [...merged].sort((a, b) => {
    const map: Record<string, number | string> = {
      supplier_code: 0,
      clean: a.total_clean,
      quarantine: a.total_quarantine,
      accuracy: a.acc?.weighted_accuracy ?? 0,
      format: a.gt?.file_format ?? "",
    };
    const bmap: Record<string, number | string> = {
      supplier_code: 0,
      clean: b.total_clean,
      quarantine: b.total_quarantine,
      accuracy: b.acc?.weighted_accuracy ?? 0,
      format: b.gt?.file_format ?? "",
    };
    const av = sortCol === "supplier_code" ? a.supplier_code : map[sortCol];
    const bv = sortCol === "supplier_code" ? b.supplier_code : bmap[sortCol];
    const cmp = av < bv ? -1 : av > bv ? 1 : 0;
    return sortDir === "asc" ? cmp : -cmp;
  });

  function Th({ col, label }: { col: string; label: string }) {
    const active = sortCol === col;
    return (
      <th className="p-2 border cursor-pointer select-none hover:bg-gray-100 whitespace-nowrap text-xs text-gray-600 uppercase tracking-wide"
        onClick={() => toggle(col)}>
        {label} {active ? (sortDir === "asc" ? "▲" : "▼") : ""}
      </th>
    );
  }

  if (!sorted.length) return <EmptyState msg="No supplier data" />;
  return (
    <div className="overflow-x-auto">
      <table className="w-full text-sm border-collapse">
        <thead>
          <tr className="bg-gray-50">
            <Th col="supplier_code" label="Supplier" />
            <Th col="format" label="Format" />
            <th className="p-2 border text-xs text-gray-600 uppercase">Batches</th>
            <Th col="clean" label="Clean" />
            <Th col="quarantine" label="Quarantine" />
            <th className="p-2 border text-xs text-gray-600 uppercase">Clean %</th>
            <th className="p-2 border text-xs text-gray-600 uppercase whitespace-nowrap">Exp Quar</th>
            <th className="p-2 border text-xs text-gray-600 uppercase whitespace-nowrap">Quar Dev (abs)</th>
            <th className="p-2 border text-xs text-gray-600 uppercase whitespace-nowrap">Quar Dev (%)</th>
            <th className="p-2 border text-xs text-gray-600 uppercase whitespace-nowrap">Exp Error %</th>
            <th className="p-2 border text-xs text-gray-600 uppercase whitespace-nowrap">TP / FN / FP</th>
            <Th col="accuracy" label="Weighted Acc" />
            <th className="p-2 border text-xs text-gray-600 uppercase whitespace-nowrap">AI Model</th>
            <th className="p-2 border text-xs text-gray-600 uppercase whitespace-nowrap">Pattern</th>
          </tr>
        </thead>
        <tbody>
          {sorted.map((row) => {
            const total = row.total_clean + row.total_quarantine;
            const cleanPct = total > 0 ? ((row.total_clean / total) * 100).toFixed(1) : "—";
            const acc = row.acc;
            const gt = row.gt;
            return (
              <tr key={row.supplier_code}
                className="hover:bg-blue-50 border-b cursor-pointer transition-colors"
                onClick={() => onSelect(row.supplier_code)}>
                <td className="p-2 border font-medium text-blue-700">{row.supplier_code}</td>
                <td className="p-2 border">
                  <span className="px-2 py-0.5 rounded text-xs bg-gray-100 text-gray-600">{gt?.file_format ?? "—"}</span>
                </td>
                <td className="p-2 border text-right text-gray-600">{row.batches.length}</td>
                <td className="p-2 border text-right text-green-700 font-medium">{row.total_clean.toLocaleString()}</td>
                <td className="p-2 border text-right text-orange-600 font-medium">{row.total_quarantine.toLocaleString()}</td>
                <td className="p-2 border text-right">{cleanPct}{total > 0 ? "%" : ""}</td>
                {(() => {
                  const expQ = gt ? Math.round((gt.expected_error_rate_pct / 100) * total) : null;
                  const actQ = row.total_quarantine;
                  const devAbs = expQ !== null ? actQ - expQ : null;
                  const devPct = expQ !== null && expQ > 0 ? ((actQ - expQ) / expQ * 100) : null;
                  const devCls = devAbs === null ? "" : Math.abs(devAbs) <= 5 ? "text-green-600" : devAbs > 0 ? "text-orange-600" : "text-red-600";
                  return (
                    <>
                      <td className="p-2 border text-right text-gray-400">{expQ !== null ? expQ.toLocaleString() : "—"}</td>
                      <td className={`p-2 border text-right font-medium ${devCls}`}>
                        {devAbs !== null ? `${devAbs >= 0 ? "+" : ""}${devAbs.toLocaleString()}` : "—"}
                      </td>
                      <td className={`p-2 border text-right ${devCls}`}>
                        {devPct !== null ? `${devPct >= 0 ? "+" : ""}${devPct.toFixed(1)}%` : "—"}
                      </td>
                    </>
                  );
                })()}
                <td className="p-2 border text-right text-gray-400">{gt ? `${gt.expected_error_rate_pct}%` : "—"}</td>
                <td className="p-2 border text-center text-xs">
                  {acc
                    ? <><span className="text-green-600">{acc.tp.toLocaleString()}</span>{" / "}<span className="text-red-600">{acc.fn.toLocaleString()}</span>{" / "}<span className="text-orange-600">{acc.fp.toLocaleString()}</span></>
                    : "—"}
                </td>
                <td className="p-2 border text-right">
                  {acc ? <AccuracyBadge pct={acc.weighted_accuracy} /> : "—"}
                </td>
                <td className="p-2 border text-center">
                  {row.ai_model
                    ? <span className="px-2 py-0.5 rounded text-xs font-medium bg-emerald-100 text-emerald-700">{row.ai_model}</span>
                    : <span className="text-gray-300">—</span>}
                </td>
                <td className="p-2 border text-center">
                  {row.communication_pattern
                    ? <span className="px-2 py-0.5 rounded text-xs bg-violet-100 text-violet-700">{row.communication_pattern}</span>
                    : <span className="text-gray-300">—</span>}
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
      <p className="text-xs text-gray-400 mt-1">Click a row to see per-batch details</p>
    </div>
  );
}

// ── Batch Sub-Dashboard Modal ──────────────────────────────────────────────────

function BatchSubDashboard({ supplierCode, stat, gt, rules, onClose }: {
  supplierCode: string;
  stat: SupplierStat | undefined;
  gt: GroundTruth | undefined;
  rules: RuleAssoc[];
  onClose: () => void;
}) {
  if (!stat) return null;
  const total = stat.total_clean + stat.total_quarantine;
  const cleanPct = total > 0 ? ((stat.total_clean / total) * 100).toFixed(1) : "0.0";
  const quarPct = total > 0 ? ((stat.total_quarantine / total) * 100).toFixed(1) : "0.0";
  const expectedErrors = gt ? Math.round((gt.expected_error_rate_pct / 100) * total) : 0;
  const tp = Math.min(stat.total_quarantine, expectedErrors);
  const fp = Math.max(0, stat.total_quarantine - expectedErrors);
  const fn = Math.max(0, expectedErrors - stat.total_quarantine);
  const tn = Math.max(0, (total - expectedErrors) - fp);
  const denom = tp + tn + 2 * fn + fp;
  const wAcc = denom > 0 ? (((tp + tn) / denom) * 100).toFixed(1) : "—";

  const batchData = stat.batches
    .filter((b) => b.batch_year !== null)
    .sort((a, b) => (a.batch_year ?? 0) - (b.batch_year ?? 0))
    .map((b) => ({ year: b.batch_year!, Clean: b.clean_count, Quarantine: b.quarantine_count }));

  const pieData = [
    { name: "Clean", value: stat.total_clean, fill: "#10B981" },
    { name: "Quarantine", value: stat.total_quarantine, fill: "#F59E0B" },
  ];

  const errTypes: string[] = gt
    ? (typeof gt.error_types === "string" ? JSON.parse(gt.error_types) : gt.error_types ?? [])
    : [];

  return (
    <div className="fixed inset-0 z-50 bg-black/40 flex items-start justify-center overflow-y-auto py-8 px-4">
      <div className="bg-white rounded-xl shadow-2xl w-full max-w-4xl">
        <div className="flex items-center justify-between p-5 border-b">
          <div>
            <h2 className="text-lg font-semibold text-gray-800">{supplierCode}</h2>
            <p className="text-sm text-gray-500">{gt?.description ?? "Batch detail"}</p>
          </div>
          <div className="flex items-center gap-3">
            {gt && <span className="px-3 py-1 bg-gray-100 text-gray-600 rounded text-sm font-medium">{gt.file_format}</span>}
            <button onClick={onClose} className="p-2 hover:bg-gray-100 rounded text-gray-500 text-xl">×</button>
          </div>
        </div>

        <div className="grid grid-cols-4 gap-3 p-5">
          {[
            { label: "Total Records", value: total.toLocaleString(), cls: "bg-blue-50 text-blue-700" },
            { label: `Clean (${cleanPct}%)`, value: stat.total_clean.toLocaleString(), cls: "bg-green-50 text-green-700" },
            { label: `Quarantine (${quarPct}%)`, value: stat.total_quarantine.toLocaleString(), cls: "bg-orange-50 text-orange-600" },
            { label: "Weighted Accuracy", value: `${wAcc}%`, cls: "bg-purple-50 text-purple-700" },
          ].map((k) => (
            <div key={k.label} className={`${k.cls.split(" ")[0]} rounded-lg p-3 text-center`}>
              <div className={`text-2xl font-bold ${k.cls.split(" ")[1]}`}>{k.value}</div>
              <div className={`text-xs mt-1 ${k.cls.split(" ")[1].replace("700", "500").replace("600", "400")}`}>{k.label}</div>
            </div>
          ))}
        </div>

        <div className="grid grid-cols-2 gap-4 px-5 pb-5">
          <div className="bg-gray-50 rounded-lg p-3">
            <h3 className="text-sm font-medium text-gray-700 mb-2">By Year</h3>
            {batchData.length > 0 ? (
              <ResponsiveContainer width="100%" height={180}>
                <BarChart data={batchData} margin={{ top: 4, right: 8, left: 0, bottom: 4 }}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="year" tick={{ fontSize: 9 }} />
                  <YAxis tick={{ fontSize: 9 }} />
                  <RTooltip formatter={(v: number) => v.toLocaleString()} />
                  <Legend wrapperStyle={{ fontSize: 9 }} />
                  <Bar dataKey="Clean" fill="#10B981" />
                  <Bar dataKey="Quarantine" fill="#F59E0B" />
                </BarChart>
              </ResponsiveContainer>
            ) : <EmptyState />}
          </div>
          <div className="bg-gray-50 rounded-lg p-3">
            <h3 className="text-sm font-medium text-gray-700 mb-2">Clean vs Quarantine</h3>
            <ResponsiveContainer width="100%" height={180}>
              <RPieChart>
                <Pie data={pieData} dataKey="value" cx="50%" cy="50%" outerRadius={65}
                  label={({ name, percent }) => `${name} ${(percent * 100).toFixed(1)}%`} labelLine={false}>
                  {pieData.map((d, i) => <Cell key={i} fill={d.fill} />)}
                </Pie>
                <RTooltip formatter={(v: number) => v.toLocaleString()} />
              </RPieChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="px-5 pb-4">
          <h3 className="text-sm font-medium text-gray-700 mb-2">Per-Batch Breakdown — Expected vs Actual</h3>
          <div className="overflow-x-auto">
            <table className="w-full text-xs border-collapse">
              <thead>
                <tr className="bg-gray-50 text-gray-600 uppercase tracking-wide">
                  {["Batch", "Year", "Total", "Exp Q", "Act Q", "Dev (abs)", "Dev (%)", "Clean", "Status"].map((h) => (
                    <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {stat.batches.sort((a, b) => (a.batch_year ?? 0) - (b.batch_year ?? 0)).map((b) => {
                  const t = b.clean_count + b.quarantine_count;
                  const expQ = gt ? Math.round((gt.expected_error_rate_pct / 100) * t) : null;
                  const actQ = b.quarantine_count;
                  const devAbs = expQ !== null ? actQ - expQ : null;
                  const devPct = expQ !== null && expQ > 0 ? ((actQ - expQ) / expQ * 100) : null;
                  const dir = devAbs === null ? "—" : Math.abs(devAbs) <= 3 ? "On target" : devAbs > 0 ? "Over-quar" : "Under-quar";
                  const dirCls = dir === "On target" ? "bg-green-100 text-green-700" : dir === "Over-quar" ? "bg-orange-100 text-orange-700" : dir === "Under-quar" ? "bg-red-100 text-red-700" : "bg-gray-100 text-gray-500";
                  const devCls = devAbs === null ? "" : devAbs > 0 ? "text-orange-600" : devAbs < 0 ? "text-red-600" : "text-green-600";
                  return (
                    <tr key={b.batch_id} className="border-b hover:bg-gray-50">
                      <td className="p-2 border text-gray-700">{b.batch_name}</td>
                      <td className="p-2 border text-gray-500">{b.batch_year ?? "—"}</td>
                      <td className="p-2 border text-right">{t.toLocaleString()}</td>
                      <td className="p-2 border text-right text-gray-400">{expQ !== null ? expQ.toLocaleString() : "—"}</td>
                      <td className="p-2 border text-right text-orange-500 font-medium">{actQ.toLocaleString()}</td>
                      <td className={`p-2 border text-right font-medium ${devCls}`}>
                        {devAbs !== null ? `${devAbs >= 0 ? "+" : ""}${devAbs.toLocaleString()}` : "—"}
                      </td>
                      <td className={`p-2 border text-right ${devCls}`}>
                        {devPct !== null ? `${devPct >= 0 ? "+" : ""}${devPct.toFixed(1)}%` : "—"}
                      </td>
                      <td className="p-2 border text-right text-green-600">{b.clean_count.toLocaleString()}</td>
                      <td className="p-2 border text-center">
                        <span className={`px-1.5 py-0.5 rounded text-xs ${dirCls}`}>{dir}</span>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>

        {/* Rules summary */}
        {rules.length > 0 && (
          <div className="px-5 pb-4">
            <h3 className="text-sm font-medium text-gray-700 mb-2">
              Rules Associated ({rules.length} total — {rules.filter(r => r.type === "VALIDATE").length} validation, {rules.filter(r => r.type === "TRANSFORM").length} transform)
            </h3>
            <div className="flex flex-wrap gap-1">
              {rules.filter(r => r.type === "VALIDATE").map((r) => (
                <span key={r.id} className="px-2 py-0.5 bg-blue-50 text-blue-700 border border-blue-100 rounded text-xs">✓ {r.key_name}</span>
              ))}
              {rules.filter(r => r.type === "TRANSFORM").map((r) => (
                <span key={r.id} className="px-2 py-0.5 bg-purple-50 text-purple-700 border border-purple-100 rounded text-xs">⇒ {r.key_name}</span>
              ))}
            </div>
          </div>
        )}

        {errTypes.length > 0 && (
          <div className="px-5 pb-5">
            <h3 className="text-sm font-medium text-gray-700 mb-2">Injected Error Types</h3>
            <div className="flex flex-wrap gap-1.5">
              {errTypes.map((e) => (
                <span key={e} className="px-2 py-0.5 bg-red-50 text-red-600 rounded text-xs border border-red-100">
                  {e.replace(/_/g, " ")}
                </span>
              ))}
            </div>
            {gt && <p className="text-xs text-gray-400 mt-2">Expected error rate: <strong>{gt.expected_error_rate_pct}%</strong></p>}
          </div>
        )}
      </div>
    </div>
  );
}

// ── Ground Truth Tab ────────────────────────────────────────────────────────────

function GroundTruthTab({ accuracyRows }: { accuracyRows: AccuracyRow[] }) {
  if (!accuracyRows.length) return <EmptyState msg="No ground truth data" />;
  const totalTP = accuracyRows.reduce((a, r) => a + r.tp, 0);
  const totalTN = accuracyRows.reduce((a, r) => a + r.tn, 0);
  const totalFP = accuracyRows.reduce((a, r) => a + r.fp, 0);
  const totalFN = accuracyRows.reduce((a, r) => a + r.fn, 0);
  const denom = totalTP + totalTN + 2 * totalFN + totalFP;
  const overallAcc = denom > 0 ? (((totalTP + totalTN) / denom) * 100).toFixed(1) : "—";

  return (
    <div className="space-y-5">
      <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
        {[
          { label: "True Positives", sub: "Errors caught", value: totalTP.toLocaleString(), color: "bg-green-50 border-green-200 text-green-700 text-green-500" },
          { label: "True Negatives", sub: "Clean passed", value: totalTN.toLocaleString(), color: "bg-blue-50 border-blue-200 text-blue-700 text-blue-500" },
          { label: "False Positives", sub: "Over-quarantined", value: totalFP.toLocaleString(), color: "bg-orange-50 border-orange-200 text-orange-600 text-orange-400" },
          { label: "False Negatives", sub: "Missed errors ⚠", value: totalFN.toLocaleString(), color: "bg-red-50 border-red-200 text-red-700 text-red-500" },
          { label: "Overall Weighted Acc", sub: "(TP+TN)/(TP+TN+2FN+FP)", value: `${overallAcc}%`, color: "bg-purple-50 border-purple-200 text-purple-700 text-purple-500" },
        ].map((k) => {
          const [bg, border, text, sub] = k.color.split(" ");
          return (
            <div key={k.label} className={`${bg} border ${border} rounded-lg p-3 text-center`}>
              <div className={`text-xl font-bold ${text}`}>{k.value}</div>
              <div className={`text-xs font-medium mt-0.5 ${text}`}>{k.label}</div>
              <div className={`text-xs ${sub}`}>{k.sub}</div>
            </div>
          );
        })}
      </div>

      <div className="grid grid-cols-2 gap-4">
        <div className="bg-white border rounded-lg p-4">
          <h3 className="text-sm font-medium text-gray-700 mb-2">Weighted vs Simple Accuracy</h3>
          <AccuracyBarChart rows={accuracyRows} />
        </div>
        <div className="bg-white border rounded-lg p-4">
          <h3 className="text-sm font-medium text-gray-700 mb-2">TP / TN / FP / FN Breakdown</h3>
          <TPFNBreakdownChart rows={accuracyRows} />
        </div>
      </div>

      <div className="bg-white border rounded-lg p-4">
        <h3 className="text-sm font-medium text-gray-700 mb-3">Expected vs Actual Quarantine</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-xs border-collapse">
            <thead>
              <tr className="bg-gray-50 text-gray-600 uppercase tracking-wide text-left">
                {["Supplier", "Fmt", "Total", "Exp Errors", "Exp Clean", "Act Clean", "Act Quar", "TP", "TN", "FP", "FN", "Exp %", "Act Quar %", "Weighted Acc"].map((h) => (
                  <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {accuracyRows.map((r) => {
                const aqPct = r.total > 0 ? ((r.actual_quarantine / r.total) * 100).toFixed(1) : "0.0";
                const delta = parseFloat(aqPct) - r.expected_error_rate_pct;
                const deltaClass = Math.abs(delta) < 2 ? "text-green-600" : delta < 0 ? "text-red-600" : "text-orange-600";
                return (
                  <tr key={r.supplier_code} className="border-b hover:bg-gray-50">
                    <td className="p-2 border font-medium text-gray-700">{r.supplier_code}</td>
                    <td className="p-2 border"><span className="px-1.5 py-0.5 bg-gray-100 rounded text-xs">{r.file_format}</span></td>
                    <td className="p-2 border text-right">{r.total.toLocaleString()}</td>
                    <td className="p-2 border text-right text-orange-500">{r.expected_errors.toLocaleString()}</td>
                    <td className="p-2 border text-right text-blue-400">{r.expected_clean.toLocaleString()}</td>
                    <td className="p-2 border text-right text-green-600">{r.actual_clean.toLocaleString()}</td>
                    <td className="p-2 border text-right text-orange-600">{r.actual_quarantine.toLocaleString()}</td>
                    <td className="p-2 border text-right text-green-600 font-semibold">{r.tp.toLocaleString()}</td>
                    <td className="p-2 border text-right text-blue-600 font-semibold">{r.tn.toLocaleString()}</td>
                    <td className="p-2 border text-right text-orange-500">{r.fp.toLocaleString()}</td>
                    <td className="p-2 border text-right text-red-600 font-bold">{r.fn.toLocaleString()}</td>
                    <td className="p-2 border text-right text-gray-400">{r.expected_error_rate_pct}%</td>
                    <td className={`p-2 border text-right font-medium ${deltaClass}`}>{aqPct}%</td>
                    <td className="p-2 border text-right"><AccuracyBadge pct={r.weighted_accuracy} /></td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
        <p className="text-xs text-gray-400 mt-2">
          Weighted Accuracy = (TP+TN)/(TP+TN+2×FN+FP) × 100. FN penalised 2× — erroneous data passing through is worse than over-quarantining clean data.
        </p>
      </div>
    </div>
  );
}

// ── AI cost / token / timing panel ──────────────────────────────────────────────

// eslint-disable-next-line @typescript-eslint/no-explicit-any
function AiMetricsPanel({ ai }: { ai: any }) {
  if (!ai || !ai.overall || ai.overall.runs === undefined)
    return <EmptyState msg="No AI execution metrics yet" />;
  const o = ai.overall;
  const fmtCost = (c: number) => `$${Number(c).toFixed(4)}`;
  const fmtNum = (n: number) => Number(n).toLocaleString();
  const fmtMs = (n: number) => `${(Number(n) / 1000).toFixed(1)}s`;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const Table = ({ title, rows, keyCol }: { title: string; rows: any[]; keyCol: string }) => (
    <div className="bg-white rounded-lg border p-4">
      <h3 className="text-sm font-medium text-gray-700 mb-2">{title}</h3>
      <div className="overflow-x-auto">
        <table className="w-full text-xs">
          <thead>
            <tr className="text-left text-gray-500 border-b">
              <th className="py-1 pr-3">{keyCol}</th>
              <th className="py-1 px-2 text-right">Runs</th>
              <th className="py-1 px-2 text-right">Tokens In</th>
              <th className="py-1 px-2 text-right">Tokens Out</th>
              <th className="py-1 px-2 text-right">Cost (USD)</th>
              <th className="py-1 px-2 text-right">Avg Time</th>
              <th className="py-1 px-2 text-right">Avg Rules</th>
              <th className="py-1 px-2 text-right">Avg Fields</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((r, i) => (
              <tr key={i} className="border-b last:border-0 hover:bg-gray-50">
                <td className="py-1 pr-3 font-medium text-gray-700">{r[keyCol]}</td>
                <td className="py-1 px-2 text-right">{r.runs}</td>
                <td className="py-1 px-2 text-right">{fmtNum(r.tokens_in)}</td>
                <td className="py-1 px-2 text-right">{fmtNum(r.tokens_out)}</td>
                <td className="py-1 px-2 text-right">{fmtCost(r.cost_usd)}</td>
                <td className="py-1 px-2 text-right">{fmtMs(r.avg_duration_ms)}</td>
                <td className="py-1 px-2 text-right">{r.avg_rules_mapped}</td>
                <td className="py-1 px-2 text-right">{r.avg_field_mappings}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
  return (
    <div className="flex flex-col gap-4">
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        <KpiCard label="AI Runs" value={fmtNum(o.runs)} borderColor="border-blue-400" />
        <KpiCard label="Total AI Cost" value={fmtCost(o.cost_usd)} borderColor="border-emerald-400" />
        <KpiCard label="Total Tokens" value={fmtNum(o.tokens_in + o.tokens_out)}
          sub={`${fmtNum(o.tokens_in)} in / ${fmtNum(o.tokens_out)} out`} borderColor="border-amber-400" />
        <KpiCard label="Avg Round Time" value={fmtMs(o.avg_duration_ms)} borderColor="border-violet-400" />
      </div>
      <Table title="By AI Model" rows={ai.by_model} keyCol="ai_model" />
      <Table title="By Communication Pattern" rows={ai.by_pattern} keyCol="communication_pattern" />
      <Table title="By Model × Pattern" rows={ai.by_model_pattern.map(
        // eslint-disable-next-line @typescript-eslint/no-explicit-any
        (r: any) => ({ ...r, combo: `${r.ai_model} · ${r.communication_pattern}` }))} keyCol="combo" />
    </div>
  );
}

// ── Main Page ──────────────────────────────────────────────────────────────────

type TabKey = "overview" | "accuracy" | "timing" | "ground-truth";

export default function IngestionDashboardPage() {
  const [profile, setProfile] = useState("phase3");
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState<TabKey>("overview");

  const [summary, setSummary] = useState<DashboardSummary>({
    total_companies: 0, total_records_published: 0, total_batches: 0, suppliers: [],
  });
  const [timeline, setTimeline] = useState<TimelineEntry[]>([]);
  const [audits, setAudits] = useState<AuditBatch[]>([]);
  const [supplierStats, setSupplierStats] = useState<SupplierStat[]>([]);
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const [aiMetrics, setAiMetrics] = useState<any>(null);
  const [groundTruth, setGroundTruth] = useState<GroundTruth[]>([]);
  const [rules, setRules] = useState<RuleAssoc[]>([]);
  const [supplierIdMap, setSupplierIdMap] = useState<Record<string, number>>({});
  const [selectedSupplier, setSelectedSupplier] = useState<string | null>(null);

  const fetchAll = useCallback(async (p: string) => {
    setLoading(true);
    try {
      const [sumRes, tlRes, auditRes, statsRes, gtRes, rulesRes, suppliersRes, aiRes] = await Promise.all([
        fetch(`/api/bff/dashboard/summary?profile=${p}`),
        fetch(`/api/bff/dashboard/timeline?profile=${p}`),
        fetch(`/api/bff/dashboard/audit?profile=${p}`),
        fetch(`/api/bff/dashboard/supplier-stats`),
        fetch(`/api/bff/dashboard/ground-truth`),
        fetch(`/api/bff/data-processor/supplier-rules`),
        fetch(`/api/bff/data-processor/suppliers`),
        fetch(`/api/bff/dashboard/ai-metrics`),
      ]);
      if (sumRes.ok) setSummary(await sumRes.json());
      if (tlRes.ok) setTimeline(await tlRes.json());
      if (auditRes.ok) setAudits(await auditRes.json());
      if (statsRes.ok) setSupplierStats(await statsRes.json());
      if (gtRes.ok) setGroundTruth(await gtRes.json());
      if (aiRes.ok) setAiMetrics(await aiRes.json());
      if (rulesRes.ok) setRules(await rulesRes.json());
      if (suppliersRes.ok) {
        const sups = await suppliersRes.json();
        const map: Record<string, number> = {};
        for (const s of sups) map[s.supplier_code] = s.id;
        setSupplierIdMap(map);
      }
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { fetchAll(profile); }, [profile, fetchAll]);

  // Filter supplier stats to only those that have audit entries in the active profile.
  // The `audits` array is already profile-scoped; derive the allowed set from it.
  const profileSupplierCodes = new Set(audits.map((a) => a.supplier_code).filter(Boolean) as string[]);
  const filteredStats = profileSupplierCodes.size > 0
    ? supplierStats.filter((s) => profileSupplierCodes.has(s.supplier_code))
    : supplierStats;

  const supplierCodes = Array.from(new Set(filteredStats.map((s) => s.supplier_code)));

  // One accuracy row per supplier-combo, joined to its base supplier's ground truth.
  const gtByBase = Object.fromEntries(groundTruth.map((g) => [g.supplier_code, g]));
  const accuracyRows: AccuracyRow[] = filteredStats.flatMap((stat) => {
    const gt = gtByBase[baseSupplierCode(stat.supplier_code)];
    if (!gt) return [];
    return [{ ...calcAccuracy(gt, stat), supplier_code: stat.supplier_code }];
  });

  const totalClean = filteredStats.reduce((a, s) => a + s.total_clean, 0);
  const totalQuar = filteredStats.reduce((a, s) => a + s.total_quarantine, 0);
  const overallTP = accuracyRows.reduce((a, r) => a + r.tp, 0);
  const overallTN = accuracyRows.reduce((a, r) => a + r.tn, 0);
  const overallFN = accuracyRows.reduce((a, r) => a + r.fn, 0);
  const overallFP = accuracyRows.reduce((a, r) => a + r.fp, 0);
  const wDenom = overallTP + overallTN + 2 * overallFN + overallFP;
  const weightedAcc = wDenom > 0 ? (((overallTP + overallTN) / wDenom) * 100).toFixed(1) : "—";

  const selectedStat = filteredStats.find((s) => s.supplier_code === selectedSupplier);
  const selectedGT = groundTruth.find((g) => g.supplier_code === selectedSupplier);

  const TABS: { key: TabKey; label: string }[] = [
    { key: "overview", label: "Overview" },
    { key: "accuracy", label: "Accuracy Analysis" },
    { key: "timing", label: "Step Timing" },
    { key: "ground-truth", label: "Ground Truth" },
  ];

  return (
    <div className="space-y-5">
      {/* Header */}
      <div className="flex items-center justify-between flex-wrap gap-3">
        <h2 className="text-xl font-semibold text-gray-800">Ingestion Dashboard</h2>
        <div className="flex items-center gap-3">
          <label className="text-sm text-gray-600">Profile:</label>
          <select value={profile} onChange={(e) => setProfile(e.target.value)}
            className="border rounded px-3 py-1.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500">
            {PROFILES.map((p) => <option key={p}>{p}</option>)}
          </select>
          <button onClick={() => fetchAll(profile)} disabled={loading}
            className="px-3 py-1.5 bg-blue-600 text-white text-sm rounded hover:bg-blue-700 disabled:opacity-50">
            {loading
              ? <span className="flex items-center gap-1"><span className="inline-block w-3 h-3 border-2 border-white border-t-transparent rounded-full animate-spin" />Loading</span>
              : "↻ Refresh"}
          </button>
        </div>
      </div>

      {/* KPI Row */}
      <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
        <KpiCard label="Total Companies" value={summary.total_companies.toLocaleString()} borderColor="border-blue-400" />
        <KpiCard label="Records Published" value={summary.total_records_published.toLocaleString()} borderColor="border-green-400" />
        <KpiCard label="Total Batches" value={summary.total_batches} borderColor="border-purple-400" />
        <KpiCard
          label={<span className="flex items-center gap-1 uppercase tracking-wide">Weighted Accuracy<AccuracyTooltip /></span>}
          value={`${weightedAcc}%`}
          sub="Across all suppliers"
          borderColor="border-orange-400"
        />
        <KpiCard label="Clean / Quarantine" value={`${totalClean.toLocaleString()} / ${totalQuar.toLocaleString()}`}
          sub="Total records processed" borderColor="border-teal-400" />
      </div>

      {/* Tab Navigation */}
      <div className="flex border-b">
        {TABS.map((t) => (
          <button key={t.key} onClick={() => setActiveTab(t.key)}
            className={`px-4 py-2 text-sm font-medium border-b-2 transition-colors ${activeTab === t.key
              ? "border-blue-600 text-blue-700"
              : "border-transparent text-gray-500 hover:text-gray-700"}`}>
            {t.label}
          </button>
        ))}
      </div>

      {/* Tab Content */}
      {loading ? (
        <div className="space-y-4"><Skeleton /><Skeleton /></div>
      ) : (
        <>
          {/* OVERVIEW */}
          {activeTab === "overview" && (
            <div className="space-y-5">
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="md:col-span-2 bg-white rounded-lg border p-4">
                  <h3 className="text-sm font-medium text-gray-700 mb-3">Records by Supplier and Year</h3>
                  <SupplierYearBarChart timeline={timeline} />
                </div>
                <div className="bg-white rounded-lg border p-4">
                  <h3 className="text-sm font-medium text-gray-700 mb-3">Clean vs Quarantine</h3>
                  <CleanVsQuarantinePie stats={filteredStats} />
                  <div className="flex justify-around text-xs mt-2">
                    <span className="text-green-600 font-medium">{totalClean.toLocaleString()} clean</span>
                    <span className="text-orange-500 font-medium">{totalQuar.toLocaleString()} quarantine</span>
                  </div>
                </div>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="bg-white rounded-lg border p-4">
                  <h3 className="text-sm font-medium text-gray-700 mb-3">Clean vs Quarantine per Supplier</h3>
                  <PerSupplierCleanQChart stats={filteredStats} />
                </div>
                <div className="bg-white rounded-lg border p-4">
                  <h3 className="text-sm font-medium text-gray-700 mb-3">TP / TN / FP / FN per Batch</h3>
                  <PerBatchTPFNChart supplierStats={filteredStats} groundTruth={groundTruth} />
                </div>
              </div>
              <div className="bg-white rounded-lg border p-4">
                <h3 className="text-sm font-medium text-gray-700 mb-3">Supplier Detail — click a row for batch details</h3>
                <SupplierDetailTable stats={filteredStats} groundTruth={groundTruth}
                  accuracyRows={accuracyRows} onSelect={setSelectedSupplier} />
              </div>
            </div>
          )}

          {/* ACCURACY */}
          {activeTab === "accuracy" && (
            <div className="space-y-5">
              <div className="bg-white border rounded-lg p-4">
                <div className="flex items-center gap-2 mb-1">
                  <h3 className="text-sm font-medium text-gray-700">Accuracy Metrics</h3>
                  <AccuracyTooltip />
                </div>
                <p className="text-xs text-gray-500 mb-3">
                  Comparing actual clean/quarantine split against injected error rates from the test data plan.
                  FN (missed errors) is penalised 2× in the weighted formula.
                </p>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <h4 className="text-xs font-medium text-gray-600 mb-2">Weighted vs Simple Accuracy per Supplier</h4>
                    <AccuracyBarChart rows={accuracyRows} />
                  </div>
                  <div>
                    <h4 className="text-xs font-medium text-gray-600 mb-2">TP / TN / FP / FN Breakdown</h4>
                    <TPFNBreakdownChart rows={accuracyRows} />
                  </div>
                </div>
              </div>
              <div className="bg-white border rounded-lg p-4">
                <h3 className="text-sm font-medium text-gray-700 mb-3">Per-Supplier Accuracy Detail</h3>
                <div className="overflow-x-auto">
                  <table className="w-full text-xs border-collapse">
                    <thead>
                      <tr className="bg-gray-50 text-gray-600 uppercase tracking-wide">
                        {["Supplier", "Total", "TP", "TN", "FP", "FN", "Expected Err%", "Actual Quar%", "Simple Acc", "Weighted Acc"].map((h) => (
                          <th key={h} className="p-2 border whitespace-nowrap">{h}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {accuracyRows.map((r) => {
                        const aqPct = r.total > 0 ? ((r.actual_quarantine / r.total) * 100).toFixed(1) : "0.0";
                        return (
                          <tr key={r.supplier_code} className="border-b hover:bg-gray-50">
                            <td className="p-2 border font-medium text-gray-700">{r.supplier_code}</td>
                            <td className="p-2 border text-right">{r.total.toLocaleString()}</td>
                            <td className="p-2 border text-right text-green-600 font-medium">{r.tp.toLocaleString()}</td>
                            <td className="p-2 border text-right text-blue-600 font-medium">{r.tn.toLocaleString()}</td>
                            <td className="p-2 border text-right text-orange-500">{r.fp.toLocaleString()}</td>
                            <td className="p-2 border text-right text-red-600 font-bold">{r.fn.toLocaleString()}</td>
                            <td className="p-2 border text-right">{r.expected_error_rate_pct}%</td>
                            <td className="p-2 border text-right">{aqPct}%</td>
                            <td className="p-2 border text-right"><AccuracyBadge pct={r.simple_accuracy} /></td>
                            <td className="p-2 border text-right"><AccuracyBadge pct={r.weighted_accuracy} /></td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              </div>
            </div>
          )}

          {/* TIMING */}
          {activeTab === "timing" && (
            <div className="flex flex-col gap-4">
              <AiMetricsPanel ai={aiMetrics} />
              <div className="bg-white rounded-lg border p-4">
                <div className="flex items-center justify-between mb-3">
                  <h3 className="text-sm font-medium text-gray-700">Step Timing Audit</h3>
                  <span className="text-xs text-gray-400">{audits.length} batches</span>
                </div>
                <AuditTable audits={audits} />
              </div>
            </div>
          )}

          {/* GROUND TRUTH */}
          {activeTab === "ground-truth" && <GroundTruthTab accuracyRows={accuracyRows} />}
        </>
      )}

      {/* Batch sub-dashboard modal */}
      {selectedSupplier && (
        <BatchSubDashboard
          supplierCode={selectedSupplier}
          stat={selectedStat}
          gt={selectedGT}
          rules={rules.filter((r) => r.supplier_id === supplierIdMap[selectedSupplier])}
          onClose={() => setSelectedSupplier(null)}
        />
      )}
    </div>
  );
}
