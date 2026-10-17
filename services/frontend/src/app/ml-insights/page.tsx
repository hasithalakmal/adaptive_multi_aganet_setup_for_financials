"use client";
import { useState } from "react";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, Cell, LabelList,
} from "recharts";
import ml from "../../data/ml_results.json";

type Tab = "overview" | "selection" | "conditioned" | "accuracy" | "features";

const MODEL_COLOR: Record<string, string> = {
  gptoss: "#10B981", "gpt-oss-20b": "#10B981",
  gptoss120: "#3B82F6", "gpt-oss-120b": "#3B82F6",
  qwen: "#EF4444", "qwen3.8-27b": "#EF4444",
};
const modelColor = (name: string) => {
  if (!name) return "#94A3B8";
  return MODEL_COLOR[name] ?? (name.includes("120") ? "#3B82F6" : name.includes("qwen") ? "#EF4444" : "#10B981");
};

const PATTERN_SUFFIXES = ["pipeline", "planner", "p2p"];
function modelFromCombo(mp: string): string {
  for (const p of PATTERN_SUFFIXES) {
    if (mp.endsWith(`_${p}`)) return mp.slice(0, -(p.length + 1));
  }
  return mp.split("_")[0];
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
function ChartBox({ title, children, height = 260 }: { title: string; children: any; height?: number }) {
  return (
    <div className="bg-white rounded-lg border p-4">
      <h3 className="text-sm font-medium text-gray-700 mb-3">{title}</h3>
      <ResponsiveContainer width="100%" height={height}>{children}</ResponsiveContainer>
    </div>
  );
}

const TABS: { key: Tab; label: string }[] = [
  { key: "overview", label: "Overview" },
  { key: "selection", label: "Selection Models" },
  { key: "conditioned", label: "Conditioned Analysis" },
  { key: "accuracy", label: "Accuracy Detail" },
  { key: "features", label: "Feature Importance" },
];

function Card({ label, value, sub }: { label: string; value: string | number; sub?: string }) {
  return (
    <div className="bg-white rounded-lg border p-4 flex flex-col gap-1">
      <span className="text-xs text-gray-500 uppercase tracking-wide">{label}</span>
      <span className="text-2xl font-bold text-gray-800">{value}</span>
      {sub && <span className="text-xs text-gray-400">{sub}</span>}
    </div>
  );
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
function Table({ cols, rows, highlight }: { cols: { k: string; label: string; fmt?: (v: any) => string }[]; rows: any[]; highlight?: (r: any) => boolean }) {
  return (
    <div className="bg-white rounded-lg border p-4 overflow-x-auto">
      <table className="w-full text-xs">
        <thead>
          <tr className="text-left text-gray-500 border-b">
            {cols.map((c) => <th key={c.k} className="py-1 px-2">{c.label}</th>)}
          </tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i} className={`border-b last:border-0 ${highlight?.(r) ? "bg-emerald-50 font-medium" : "hover:bg-gray-50"}`}>
              {cols.map((c) => <td key={c.k} className="py-1 px-2">{c.fmt ? c.fmt(r[c.k]) : String(r[c.k] ?? "")}</td>)}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

const pct = (v: number) => `${(Number(v) * (Number(v) <= 1 ? 100 : 1)).toFixed(1)}%`;
const pctRaw = (v: number) => `${Number(v).toFixed(1)}%`;

export default function MLInsightsPage() {
  const [tab, setTab] = useState<Tab>("overview");
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const m: any = ml;
  const topAlgo = m.cv_results.filter((r: { target: string }) => r.target === "weighted_accuracy")
    .sort((a: { top1_selection_acc: number }, b: { top1_selection_acc: number }) => b.top1_selection_acc - a.top1_selection_acc)[0];

  return (
    <div className="p-6 flex flex-col gap-4">
      <div>
        <h1 className="text-xl font-semibold text-gray-800">🧠 ML Insights — Model & Pattern Selection</h1>
        <p className="text-sm text-gray-500">
          {m.scope.datasets} datasets × {m.scope.models} models × {m.scope.patterns} patterns ·
          {" "}{m.scope.training_rows} training rows · generated {m.generated_at}
        </p>
      </div>

      <div className="flex gap-1 border-b">
        {TABS.map((t) => (
          <button key={t.key} onClick={() => setTab(t.key)}
            className={`px-3 py-2 text-sm border-b-2 -mb-px ${tab === t.key ? "border-blue-500 text-blue-600 font-medium" : "border-transparent text-gray-500 hover:text-gray-700"}`}>
            {t.label}
          </button>
        ))}
      </div>

      {tab === "overview" && (
        <div className="flex flex-col gap-4">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            <Card label="Best AI Model" value={m.best_model[0].ai_model} sub={`weighted acc ${pct(m.best_model[0].weighted_accuracy)}`} />
            <Card label="Best Pattern" value={m.best_pattern[0].pattern} sub={`weighted acc ${pct(m.best_pattern[0].weighted_accuracy)}`} />
            <Card label="Chosen Selector" value={m.chosen_algo} sub={`top-1 acc ${pct(topAlgo.top1_selection_acc)}`} />
            <Card label="Selection Regret" value={Number(topAlgo.mean_regret).toFixed(3)} sub="accuracy lost vs oracle" />
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <ChartBox title="AI model — weighted accuracy (%)">
              <BarChart data={m.best_model.map((r: { ai_model: string; weighted_accuracy: number }) => ({ name: r.ai_model, acc: +(r.weighted_accuracy * 100).toFixed(1) }))}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="name" tick={{ fontSize: 11 }} />
                <YAxis tick={{ fontSize: 11 }} domain={[0, 100]} />
                <Tooltip formatter={(v) => `${v}%`} />
                <Bar dataKey="acc" radius={[4, 4, 0, 0]}>
                  <LabelList dataKey="acc" position="top" formatter={(v: number) => `${v}%`} style={{ fontSize: 11 }} />
                  {m.best_model.map((r: { ai_model: string }, i: number) => <Cell key={i} fill={modelColor(r.ai_model)} />)}
                </Bar>
              </BarChart>
            </ChartBox>
            <ChartBox title="Communication pattern — weighted accuracy (%)">
              <BarChart data={m.best_pattern.map((r: { pattern: string; weighted_accuracy: number }) => ({ name: r.pattern, acc: +(r.weighted_accuracy * 100).toFixed(1) }))}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="name" tick={{ fontSize: 11 }} />
                <YAxis tick={{ fontSize: 11 }} domain={[0, 100]} />
                <Tooltip formatter={(v) => `${v}%`} />
                <Bar dataKey="acc" fill="#6366F1" radius={[4, 4, 0, 0]}>
                  <LabelList dataKey="acc" position="top" formatter={(v: number) => `${v}%`} style={{ fontSize: 11 }} />
                </Bar>
              </BarChart>
            </ChartBox>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <h3 className="text-sm font-medium text-gray-700 mb-2">AI model ranking (weighted accuracy)</h3>
              <Table cols={[{ k: "ai_model", label: "Model" }, { k: "weighted_accuracy", label: "Weighted Acc", fmt: pct }]}
                rows={m.best_model} highlight={(r) => r.ai_model === m.best_model[0].ai_model} />
            </div>
            <div>
              <h3 className="text-sm font-medium text-gray-700 mb-2">Communication pattern ranking</h3>
              <Table cols={[{ k: "pattern", label: "Pattern" }, { k: "weighted_accuracy", label: "Weighted Acc", fmt: pct }]}
                rows={m.best_pattern} highlight={(r) => r.pattern === m.best_pattern[0].pattern} />
            </div>
          </div>
          <p className="text-xs text-gray-400">
            Key finding: the best choice is conditional — see the Conditioned Analysis tab (e.g. a larger model wins at high volume), which motivates the learned selector.
          </p>
        </div>
      )}

      {tab === "selection" && (
        <div className="flex flex-col gap-3">
          <p className="text-sm text-gray-600">
            Predict-then-rank: a regressor scores all 9 candidates per file; argmax is chosen. Validated with
            leave-one-dataset-out CV. <b>{m.chosen_algo}</b> wins on top-1 selection accuracy.
          </p>
          <ChartBox title="Top-1 selection accuracy by algorithm (accuracy target, %)">
            <BarChart data={m.cv_results.filter((r: { target: string }) => r.target === "weighted_accuracy")
              .map((r: { algo: string; top1_selection_acc: number }) => ({ name: r.algo, acc: +(r.top1_selection_acc * 100).toFixed(1) }))}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="name" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} domain={[0, 100]} />
              <Tooltip formatter={(v) => `${v}%`} />
              <Bar dataKey="acc" radius={[4, 4, 0, 0]}>
                <LabelList dataKey="acc" position="top" formatter={(v: number) => `${v}%`} style={{ fontSize: 11 }} />
                {m.cv_results.filter((r: { target: string }) => r.target === "weighted_accuracy")
                  .map((r: { algo: string }, i: number) => <Cell key={i} fill={r.algo === m.chosen_algo ? "#10B981" : "#94A3B8"} />)}
              </Bar>
            </BarChart>
          </ChartBox>
          <Table
            cols={[
              { k: "algo", label: "Algorithm" }, { k: "target", label: "Target" },
              { k: "top1_selection_acc", label: "Top-1 Sel. Acc", fmt: pct },
              { k: "mean_regret", label: "Mean Regret", fmt: (v) => Number(v).toFixed(3) },
              { k: "pred_MAE", label: "Pred MAE", fmt: (v) => Number(v).toFixed(3) },
              { k: "pred_R2", label: "Pred R²", fmt: (v) => Number(v).toFixed(2) },
              { k: "folds", label: "Folds" },
            ]}
            rows={m.cv_results}
            highlight={(r) => r.algo === m.chosen_algo && r.target === "weighted_accuracy"} />
          <p className="text-xs text-gray-400">
            Note: point-prediction R²≈0 (small data) but ranking selects well — decision quality ≠ value estimation.
          </p>
        </div>
      )}

      {tab === "conditioned" && (
        <div className="flex flex-col gap-3">
          <p className="text-sm text-gray-600">Best model &amp; pattern within volume and data-issue strata.</p>
          <ChartBox title="Best-model weighted accuracy by stratum (bar colour = winning model)" height={300}>
            <BarChart data={m.conditioned.map((r: { dimension: string; bucket: string; best_model: string; best_model_acc: number }) =>
              ({ name: `${r.dimension}·${r.bucket}`, acc: +(r.best_model_acc * 100).toFixed(1), model: r.best_model }))}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="name" tick={{ fontSize: 10 }} angle={-15} textAnchor="end" height={50} />
              <YAxis tick={{ fontSize: 11 }} domain={[0, 100]} />
              <Tooltip formatter={(v: number) => `${v}%`} />
              <Bar dataKey="acc" radius={[4, 4, 0, 0]}>
                <LabelList dataKey="model" position="top" style={{ fontSize: 9, fill: "#6b7280" }} />
                {m.conditioned.map((r: { best_model: string }, i: number) => <Cell key={i} fill={modelColor(r.best_model)} />)}
              </Bar>
            </BarChart>
          </ChartBox>
          <Table
            cols={[
              { k: "dimension", label: "Dimension" }, { k: "bucket", label: "Stratum" }, { k: "n", label: "n" },
              { k: "best_model", label: "Best Model" }, { k: "best_model_acc", label: "Acc", fmt: pct },
              { k: "best_pattern", label: "Best Pattern" }, { k: "best_pattern_acc", label: "Acc", fmt: pct },
            ]}
            rows={m.conditioned} />
        </div>
      )}

      {tab === "accuracy" && (
        <div className="flex flex-col gap-3">
          <p className="text-sm text-gray-600">Confusion-matrix metrics per model × pattern (micro-averaged over datasets).</p>
          <ChartBox title="Weighted accuracy by model × pattern (%)" height={320}>
            <BarChart data={m.accuracy_by_model_pattern.map((r: { model_pattern: string; weighted_accuracy_pct: number }) =>
              ({ name: r.model_pattern.replace("_", "·"), acc: +Number(r.weighted_accuracy_pct).toFixed(1), model: modelFromCombo(r.model_pattern) }))}
              margin={{ bottom: 40 }}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="name" tick={{ fontSize: 9 }} angle={-25} textAnchor="end" height={60} interval={0} />
              <YAxis tick={{ fontSize: 11 }} domain={[0, 100]} />
              <Tooltip formatter={(v) => `${v}%`} />
              <Bar dataKey="acc" radius={[4, 4, 0, 0]}>
                {m.accuracy_by_model_pattern.map((r: { model_pattern: string }, i: number) => <Cell key={i} fill={modelColor(modelFromCombo(r.model_pattern))} />)}
              </Bar>
            </BarChart>
          </ChartBox>
          <Table
            cols={[
              { k: "model_pattern", label: "Model × Pattern" },
              { k: "clean_rate_pct", label: "Clean %", fmt: pctRaw },
              { k: "TP", label: "TP" }, { k: "TN", label: "TN" }, { k: "FP", label: "FP" }, { k: "FN", label: "FN" },
              { k: "precision", label: "Prec", fmt: (v) => Number(v).toFixed(3) },
              { k: "recall", label: "Recall", fmt: (v) => Number(v).toFixed(3) },
              { k: "f1", label: "F1", fmt: (v) => Number(v).toFixed(3) },
              { k: "weighted_accuracy_pct", label: "Weighted Acc", fmt: pctRaw },
              { k: "ai_cost_usd", label: "AI Cost", fmt: (v) => `$${Number(v).toFixed(4)}` },
            ]}
            rows={m.accuracy_by_model_pattern} />
        </div>
      )}

      {tab === "features" && (
        <div className="flex flex-col gap-3">
          <p className="text-sm text-gray-600">Selector feature importance / coefficients (top predictors of accuracy).</p>
          <ChartBox title="Top features (bar length = |importance| / |coefficient|)" height={340}>
            <BarChart layout="vertical"
              data={m.feature_importance.map((r: { feature: string; importance?: number; coef?: number }) =>
                ({ name: r.feature, val: +Math.abs(Number(r.importance ?? r.coef ?? 0)).toFixed(4), signed: Number(r.importance ?? r.coef ?? 0) }))}
              margin={{ left: 60 }}>
              <CartesianGrid strokeDasharray="3 3" horizontal={false} />
              <XAxis type="number" tick={{ fontSize: 10 }} />
              <YAxis type="category" dataKey="name" tick={{ fontSize: 10 }} width={140} />
              <Tooltip formatter={(v: number) => `${v}`} />
              <Bar dataKey="val" radius={[0, 4, 4, 0]}>
                {m.feature_importance.map((r: { feature: string; importance?: number; coef?: number }, i: number) =>
                  <Cell key={i} fill={(Number(r.importance ?? r.coef ?? 0) < 0) ? "#EF4444" : "#3B82F6"} />)}
              </Bar>
            </BarChart>
          </ChartBox>
          <Table
            cols={[
              { k: "feature", label: "Feature" },
              ...(m.feature_importance[0] && "importance" in m.feature_importance[0]
                ? [{ k: "importance", label: "Importance", fmt: (v: number) => Number(v).toFixed(4) }]
                : [{ k: "coef", label: "Coefficient", fmt: (v: number) => Number(v).toFixed(4) }]),
            ]}
            rows={m.feature_importance} />
        </div>
      )}
    </div>
  );
}
