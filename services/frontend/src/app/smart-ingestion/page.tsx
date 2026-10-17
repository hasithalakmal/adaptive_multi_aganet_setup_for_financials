"use client";
import { useState, useEffect, useRef } from "react";
import { fileManagerApi, Supplier, SupplierBatch } from "@/lib/api/client";

interface CandidateScore { ai_model: string; pattern: string; predicted_score: number }
interface RecommendResult {
  recommended_model: string;
  recommended_pattern: string;
  predicted_score: number;
  note: string;
  profile: Record<string, string | number>;
  ranking: CandidateScore[];
}
interface JobStatus { status: string; result?: unknown; error?: string }

const PATTERN_LABEL: Record<string, string> = {
  pipeline: "Pipeline",
  centralized_planner: "Centralized Planner",
  peer_to_peer: "Peer to Peer",
};

const MODEL_COLOR: Record<string, string> = {
  gptoss: "bg-emerald-100 text-emerald-800",
  gptoss120: "bg-blue-100 text-blue-800",
  qwen: "bg-red-100 text-red-800",
};

const STEPS = ["Upload & Profile", "ML Recommendation", "AI Ingestion", "Done"] as const;

export default function SmartIngestionPage() {
  const [step, setStep] = useState(0);

  // supplier / batch
  const [suppliers, setSuppliers] = useState<Supplier[]>([]);
  const [batches, setBatches] = useState<SupplierBatch[]>([]);
  const [supplierId, setSupplierId] = useState<number | "">("");
  const [batchId, setBatchId] = useState<number | "">("");
  const [versionId, setVersionId] = useState(1);
  const [country, setCountry] = useState("AUS");
  const fileRef = useRef<HTMLInputElement>(null);

  // recommendation
  const [rec, setRec] = useState<RecommendResult | null>(null);
  const [profiling, setProfiling] = useState(false);
  const [profileErr, setProfileErr] = useState("");

  // ingestion
  const [jobId, setJobId] = useState<string | null>(null);
  const [jobStatus, setJobStatus] = useState<JobStatus | null>(null);
  const [polling, setPolling] = useState(false);
  const [ingestErr, setIngestErr] = useState("");

  useEffect(() => {
    fileManagerApi.getSuppliers().then(setSuppliers).catch(() => {});
  }, []);

  useEffect(() => {
    if (supplierId) fileManagerApi.getBatches(Number(supplierId)).then(setBatches).catch(() => {});
  }, [supplierId]);

  useEffect(() => {
    if (!polling || !jobId) return;
    const iv = setInterval(async () => {
      try {
        const r = await fetch(`/api/bff/multi-agent/ingest/${jobId}`);
        const s: JobStatus = await r.json();
        setJobStatus(s);
        if (s.status === "COMPLETED" || s.status === "FAILED") {
          setPolling(false);
          if (s.status === "COMPLETED") setStep(3);
        }
      } catch { /* ignore */ }
    }, 3000);
    return () => clearInterval(iv);
  }, [polling, jobId]);

  async function handleProfile(e: React.FormEvent) {
    e.preventDefault();
    const file = fileRef.current?.files?.[0];
    if (!file) { setProfileErr("Select a file."); return; }
    setProfiling(true); setProfileErr(""); setRec(null);
    try {
      // Upload file first
      if (supplierId && batchId) {
        const fd = new FormData();
        fd.append("supplier_id", String(supplierId));
        fd.append("supplier_batch_id", String(batchId));
        fd.append("version_id", String(versionId));
        fd.append("file", file);
        const up = await fetch("/api/bff/file-manager/upload", { method: "POST", body: fd });
        if (!up.ok) throw new Error(`Upload failed: ${await up.text()}`);
      }
      // Profile + recommend
      const fd2 = new FormData(); fd2.append("file", file);
      const res = await fetch("/api/bff/multi-agent/recommend", { method: "POST", body: fd2 });
      if (!res.ok) throw new Error(await res.text());
      const data: RecommendResult = await res.json();
      setRec(data);
      setStep(1);
    } catch (err: unknown) {
      setProfileErr(`Error: ${(err as Error).message}`);
    } finally {
      setProfiling(false);
    }
  }

  async function handleIngest() {
    if (!rec || !supplierId || !batchId) return;
    setIngestErr(""); setStep(2);
    try {
      const body = {
        supplier_batch_id: batchId,
        version_id: versionId,
        supplier_id: supplierId,
        country: country.toUpperCase(),
        agent_type: "groq",
        model: rec.recommended_model === "gptoss120" ? "openai/gpt-oss-120b"
          : rec.recommended_model === "qwen" ? "qwen/qwen3.8-27b"
          : "openai/gpt-oss-20b",
        model_label: rec.recommended_model,
        communication_method: rec.recommended_pattern,
      };
      const res = await fetch("/api/bff/multi-agent/ingest", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (!res.ok) throw new Error(await res.text());
      const job = await res.json();
      setJobId(job.job_id);
      setJobStatus({ status: job.status });
      setPolling(true);
    } catch (err: unknown) {
      setIngestErr(`Error: ${(err as Error).message}`);
      setStep(1);
    }
  }

  return (
    <div className="p-6 max-w-3xl">
      <h1 className="text-xl font-semibold text-gray-800 mb-1">Smart Ingestion</h1>
      <p className="text-sm text-gray-500 mb-5">
        Phase 3 — ML auto-selects the best AI model and communication pattern before running AI ingestion.
      </p>

      {/* Stepper */}
      <div className="flex items-center gap-0 mb-7">
        {STEPS.map((s, i) => (
          <div key={s} className="flex items-center">
            <div className={`flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs font-medium border
              ${i < step ? "bg-emerald-100 text-emerald-700 border-emerald-300"
              : i === step ? "bg-blue-100 text-blue-700 border-blue-300"
              : "bg-gray-100 text-gray-400 border-gray-200"}`}>
              <span>{i < step ? "✓" : i + 1}</span>
              <span>{s}</span>
            </div>
            {i < STEPS.length - 1 && <div className="w-6 h-px bg-gray-300 mx-0.5" />}
          </div>
        ))}
      </div>

      {/* Step 0 — Upload & Profile */}
      <section className="bg-white border rounded-lg p-5 mb-4">
        <h2 className="font-medium text-gray-700 mb-4">1. Select Supplier &amp; Upload File</h2>
        {profileErr && <p className="mb-3 text-sm text-red-600">{profileErr}</p>}
        <form onSubmit={handleProfile} className="grid grid-cols-2 gap-4">
          <Field label="Supplier">
            <select value={supplierId} onChange={(e) => setSupplierId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select supplier</option>
              {suppliers.map((s) => <option key={s.id} value={s.id}>{s.supplier_code}</option>)}
            </select>
          </Field>
          <Field label="Batch">
            <select value={batchId} onChange={(e) => setBatchId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select batch</option>
              {batches.map((b) => <option key={b.id} value={b.id}>{b.supplier_batch_id}</option>)}
            </select>
          </Field>
          <Field label="Version">
            <input type="number" value={versionId} min={1} onChange={(e) => setVersionId(Number(e.target.value))} required className={INPUT} />
          </Field>
          <Field label="Country">
            <input value={country} onChange={(e) => setCountry(e.target.value.toUpperCase())} maxLength={3} required className={INPUT} />
          </Field>
          <div className="col-span-2">
            <Field label="CSV / XLSX File">
              <input type="file" accept=".csv,.xlsx,.xls" ref={fileRef} className="text-sm" />
            </Field>
          </div>
          <div className="col-span-2">
            <button type="submit" disabled={profiling || step > 0}
              className="px-4 py-2 bg-indigo-600 text-white rounded text-sm hover:bg-indigo-700 disabled:opacity-50">
              {profiling ? "Profiling…" : "🧠 Profile & Get Recommendation"}
            </button>
          </div>
        </form>
      </section>

      {/* Step 1 — Recommendation */}
      {rec && (
        <section className="bg-white border rounded-lg p-5 mb-4">
          <h2 className="font-medium text-gray-700 mb-4">2. ML Recommendation</h2>
          <div className="flex gap-3 mb-4">
            <div className={`rounded-lg border px-4 py-3 text-center min-w-[130px] ${MODEL_COLOR[rec.recommended_model] ?? "bg-gray-100 text-gray-700"}`}>
              <p className="text-xs uppercase tracking-wide mb-1 opacity-70">AI Model</p>
              <p className="font-bold text-base">{rec.recommended_model}</p>
              <p className="text-xs mt-0.5">score {rec.predicted_score.toFixed(3)}</p>
            </div>
            <div className="rounded-lg border px-4 py-3 text-center min-w-[180px] bg-violet-50 text-violet-800">
              <p className="text-xs uppercase tracking-wide mb-1 opacity-70">Pattern</p>
              <p className="font-bold text-base">{PATTERN_LABEL[rec.recommended_pattern] ?? rec.recommended_pattern}</p>
            </div>
          </div>
          <p className="text-xs text-gray-400 italic mb-4">{rec.note}</p>

          <details className="text-xs mb-4">
            <summary className="cursor-pointer text-indigo-600 font-medium mb-2">File profile &amp; full ranking</summary>
            <div className="grid grid-cols-2 gap-3 mt-2">
              <div>
                <p className="font-medium text-gray-600 mb-1">File Profile</p>
                <table className="w-full border text-xs">
                  <tbody>
                    {Object.entries(rec.profile).map(([k, v]) => (
                      <tr key={k} className="border-b">
                        <td className="px-2 py-1 text-gray-500">{k}</td>
                        <td className="px-2 py-1 text-right font-mono">{String(v)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div>
                <p className="font-medium text-gray-600 mb-1">All 9 Candidates</p>
                <table className="w-full border text-xs">
                  <thead className="bg-gray-50"><tr>
                    <th className="px-2 py-1 text-left">#</th>
                    <th className="px-2 py-1 text-left">Model</th>
                    <th className="px-2 py-1 text-left">Pattern</th>
                    <th className="px-2 py-1 text-right">Score</th>
                  </tr></thead>
                  <tbody>
                    {rec.ranking.map((r, i) => (
                      <tr key={i} className={`border-b ${i === 0 ? "bg-indigo-50 font-semibold" : ""}`}>
                        <td className="px-2 py-1">{i + 1}</td>
                        <td className="px-2 py-1">{r.ai_model}</td>
                        <td className="px-2 py-1">{r.pattern}</td>
                        <td className="px-2 py-1 text-right font-mono">{r.predicted_score.toFixed(4)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </details>

          {step === 1 && (
            <button onClick={handleIngest}
              className="px-4 py-2 bg-purple-600 text-white rounded text-sm hover:bg-purple-700">
              🤖 Run AI Ingestion with Selected Config
            </button>
          )}
          {ingestErr && <p className="mt-2 text-sm text-red-600">{ingestErr}</p>}
        </section>
      )}

      {/* Step 2 — Job Status */}
      {jobStatus && (
        <section className="bg-white border rounded-lg p-5 mb-4">
          <h2 className="font-medium text-gray-700 mb-3">3. AI Ingestion Progress</h2>
          <div className={`inline-flex items-center gap-2 px-3 py-1 rounded-full text-sm font-medium mb-3
            ${jobStatus.status === "COMPLETED" ? "bg-green-100 text-green-700"
            : jobStatus.status === "FAILED" ? "bg-red-100 text-red-700"
            : "bg-yellow-100 text-yellow-700"}`}>
            {polling && <span className="animate-spin inline-block">⟳</span>}
            {jobStatus.status}
          </div>
          {rec && jobStatus.status !== "FAILED" && (
            <p className="text-xs text-gray-500">
              Running with <strong>{rec.recommended_model}</strong> · <strong>{PATTERN_LABEL[rec.recommended_pattern]}</strong>
            </p>
          )}
          {jobStatus.error && <p className="mt-2 text-sm text-red-600">{jobStatus.error}</p>}
          {jobStatus.result != null && (
            <pre className="mt-3 bg-gray-50 border rounded p-3 text-xs overflow-auto max-h-48">
              {JSON.stringify(jobStatus.result as object, null, 2)}
            </pre>
          )}
        </section>
      )}

      {/* Step 3 — Done */}
      {step === 3 && (
        <section className="bg-emerald-50 border border-emerald-200 rounded-lg p-5">
          <h2 className="font-semibold text-emerald-800 mb-2">✓ AI Ingestion Complete (Phase 3)</h2>
          <p className="text-sm text-emerald-700 mb-1">
            Rules discovered using <strong>{rec?.recommended_model}</strong> · <strong>{rec && PATTERN_LABEL[rec.recommended_pattern]}</strong>
          </p>
          <p className="text-sm text-gray-600">
            Next steps: go to <strong>Ingest Data</strong> → Process Data → Handle Quarantines → Publish, or run the
            Phase 3 execution script to complete the full pipeline automatically.
          </p>
          <button onClick={() => { setStep(0); setRec(null); setJobId(null); setJobStatus(null); setBatchId(""); }}
            className="mt-3 px-3 py-1.5 bg-emerald-600 text-white rounded text-sm hover:bg-emerald-700">
            Start Another
          </button>
        </section>
      )}
    </div>
  );
}

const INPUT = "w-full border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500";
function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <div>
      <label className="block text-xs font-medium text-gray-600 mb-1">{label}</label>
      {children}
    </div>
  );
}
