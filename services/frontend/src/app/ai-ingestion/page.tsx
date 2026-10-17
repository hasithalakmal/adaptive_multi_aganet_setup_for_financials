"use client";
import { useState, useEffect, useRef } from "react";
import { fileManagerApi, multiAgentApi, AgentConfig, Supplier, SupplierBatch } from "@/lib/api/client";

export default function AIIngestionPage() {
  const [config, setConfig] = useState<AgentConfig | null>(null);
  const [configMsg, setConfigMsg] = useState("");
  const [agentType, setAgentType] = useState("claude");
  const [commMethod, setCommMethod] = useState("pipeline");
  const [claudeKey, setClaudeKey] = useState("");
  const [ollamaUrl, setOllamaUrl] = useState("http://localhost:11434");
  const [ollamaModel, setOllamaModel] = useState("llama3.2");
  const [groqKey, setGroqKey] = useState("");
  const [groqModel, setGroqModel] = useState("llama-3.3-70b-versatile");

  const [suppliers, setSuppliers] = useState<Supplier[]>([]);
  const [batches, setBatches] = useState<SupplierBatch[]>([]);
  const [ingestSupplierId, setIngestSupplierId] = useState<number | "">("");
  const [ingestBatchId, setIngestBatchId] = useState<number | "">("");
  const [versionId, setVersionId] = useState(1);
  const [country, setCountry] = useState("AUS");
  const fileRef = useRef<HTMLInputElement>(null);

  const [jobId, setJobId] = useState<string | null>(null);
  const [jobStatus, setJobStatus] = useState<{ status: string; result?: unknown; error?: string } | null>(null);
  const [ingestMsg, setIngestMsg] = useState("");
  const [polling, setPolling] = useState(false);

  const [recommendation, setRecommendation] = useState<RecommendResult | null>(null);
  const [recLoading, setRecLoading] = useState(false);
  const [recMsg, setRecMsg] = useState("");

  useEffect(() => {
    multiAgentApi.getConfig().then((c) => {
      setConfig(c);
      setAgentType(c.agent_type);
      setCommMethod(c.communication_method);
      setOllamaUrl(c.ollama_base_url);
      setOllamaModel(c.ollama_model);
      setGroqModel(c.groq_model);
    }).catch(() => {});
    fileManagerApi.getSuppliers().then(setSuppliers).catch(() => {});
  }, []);

  useEffect(() => {
    if (ingestSupplierId) {
      fileManagerApi.getBatches(Number(ingestSupplierId)).then(setBatches).catch(() => {});
    }
  }, [ingestSupplierId]);

  useEffect(() => {
    if (!polling || !jobId) return;
    const interval = setInterval(async () => {
      const status = await multiAgentApi.getIngestStatus(jobId).catch(() => null);
      if (status) {
        setJobStatus(status);
        if (status.status === "COMPLETED" || status.status === "FAILED") {
          setPolling(false);
        }
      }
    }, 3000);
    return () => clearInterval(interval);
  }, [polling, jobId]);

  async function handleSaveConfig(e: React.FormEvent) {
    e.preventDefault();
    try {
      const updated = await multiAgentApi.updateConfig({
        agent_type: agentType,
        communication_method: commMethod,
        ...(agentType === "claude" && claudeKey ? { claude_api_key: claudeKey } : {}),
        ...(agentType === "ollama" ? { ollama_base_url: ollamaUrl, ollama_model: ollamaModel } : {}),
        ...(agentType === "groq" ? { groq_api_key: groqKey, groq_model: groqModel } : {}),
      });
      setConfig(updated);
      setConfigMsg("Configuration saved.");
    } catch (err: unknown) {
      setConfigMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handleRecommend() {
    const file = fileRef.current?.files?.[0];
    if (!file) { setRecMsg("Select a file first."); return; }
    setRecLoading(true); setRecMsg(""); setRecommendation(null);
    try {
      const fd = new FormData();
      fd.append("file", file);
      const res = await fetch("/api/bff/multi-agent/recommend", { method: "POST", body: fd });
      if (!res.ok) throw new Error(await res.text());
      const data: RecommendResult = await res.json();
      setRecommendation(data);
      // map model label → agent_type
      const modelToAgent: Record<string, string> = {
        gptoss: "groq", gptoss120: "groq", qwen: "groq",
      };
      const at = modelToAgent[data.recommended_model] ?? "groq";
      setAgentType(at);
      setCommMethod(data.recommended_pattern);
      setRecMsg("Recommendation applied to configuration above.");
    } catch (err: unknown) {
      setRecMsg(`Error: ${(err as Error).message}`);
    } finally {
      setRecLoading(false);
    }
  }

  async function handleIngest(e: React.FormEvent) {
    e.preventDefault();
    setIngestMsg("");
    setJobStatus(null);

    // First upload file
    if (fileRef.current?.files?.[0]) {
      const fd = new FormData();
      fd.append("supplier_id", String(ingestSupplierId));
      fd.append("supplier_batch_id", String(ingestBatchId));
      fd.append("version_id", String(versionId));
      fd.append("file", fileRef.current.files[0]);
      try {
        await fileManagerApi.uploadFile(fd);
      } catch (err: unknown) {
        setIngestMsg(`Upload error: ${(err as Error).message}`);
        return;
      }
    }

    try {
      const job = await multiAgentApi.startIngest({
        supplier_batch_id: ingestBatchId,
        version_id: versionId,
        supplier_id: ingestSupplierId,
        country: country.toUpperCase(),
      });
      setJobId(job.job_id);
      setJobStatus({ status: job.status });
      setPolling(true);
      setIngestMsg(`Job started: ${job.job_id}`);
    } catch (err: unknown) {
      setIngestMsg(`Error: ${(err as Error).message}`);
    }
  }

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-800 mb-4">AI Powered Ingestion</h2>
      <p className="text-sm text-gray-500 mb-6">
        Automates schema analysis, rule mapping, and rule writing using a configurable LLM agent.
      </p>

      {/* Config Section */}
      <section className="bg-white border rounded-lg p-5 mb-6">
        <h3 className="font-medium text-gray-700 mb-4">Agent Configuration</h3>
        {configMsg && (
          <div className={`mb-4 px-4 py-2 rounded text-sm ${configMsg.startsWith("Error") ? "bg-red-50 text-red-700" : "bg-green-50 text-green-700"}`}>
            {configMsg}
          </div>
        )}
        {config && (
          <p className="text-xs text-gray-400 mb-3">
            Current: <strong>{config.agent_type}</strong> · <strong>{config.communication_method}</strong>
          </p>
        )}
        <form onSubmit={handleSaveConfig} className="grid grid-cols-2 gap-4 max-w-lg">
          <Field label="LLM Backend">
            <select value={agentType} onChange={(e) => setAgentType(e.target.value)} className={INPUT}>
              <option value="claude">Claude (Anthropic)</option>
              <option value="ollama">Ollama (Local)</option>
              <option value="groq">Groq</option>
            </select>
          </Field>
          <Field label="Communication Pattern">
            <select value={commMethod} onChange={(e) => setCommMethod(e.target.value)} className={INPUT}>
              <option value="pipeline">Pipeline</option>
              <option value="centralized_planner">Centralized Planner</option>
              <option value="peer_to_peer">Peer to Peer</option>
            </select>
          </Field>

          {agentType === "claude" && (
            <div className="col-span-2">
              <Field label="Anthropic API Key">
                <input type="password" value={claudeKey} onChange={(e) => setClaudeKey(e.target.value)} placeholder="sk-ant-..." className={INPUT} />
              </Field>
            </div>
          )}
          {agentType === "ollama" && (
            <>
              <Field label="Ollama Base URL"><input value={ollamaUrl} onChange={(e) => setOllamaUrl(e.target.value)} className={INPUT} /></Field>
              <Field label="Ollama Model"><input value={ollamaModel} onChange={(e) => setOllamaModel(e.target.value)} className={INPUT} /></Field>
            </>
          )}
          {agentType === "groq" && (
            <>
              <Field label="Groq API Key"><input type="password" value={groqKey} onChange={(e) => setGroqKey(e.target.value)} className={INPUT} /></Field>
              <Field label="Groq Model"><input value={groqModel} onChange={(e) => setGroqModel(e.target.value)} className={INPUT} /></Field>
            </>
          )}
          <div className="col-span-2">
            <button type="submit" className="px-4 py-2 bg-blue-600 text-white rounded text-sm hover:bg-blue-700">
              Save Configuration
            </button>
          </div>
        </form>
      </section>

      {/* Ingest Section */}
      <section className="bg-white border rounded-lg p-5">
        <h3 className="font-medium text-gray-700 mb-4">Upload &amp; Run AI Pipeline</h3>
        {ingestMsg && (
          <div className={`mb-4 px-4 py-2 rounded text-sm ${ingestMsg.startsWith("Error") || ingestMsg.startsWith("Upload") ? "bg-red-50 text-red-700" : "bg-blue-50 text-blue-700"}`}>
            {ingestMsg}
          </div>
        )}
        <form onSubmit={handleIngest} className="grid grid-cols-2 gap-4 max-w-lg">
          <Field label="Supplier">
            <select value={ingestSupplierId} onChange={(e) => setIngestSupplierId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select supplier</option>
              {suppliers.map((s) => <option key={s.id} value={s.id}>{s.supplier_code}</option>)}
            </select>
          </Field>
          <Field label="Supplier Batch">
            <select value={ingestBatchId} onChange={(e) => setIngestBatchId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select batch</option>
              {batches.map((b) => <option key={b.id} value={b.id}>{b.supplier_batch_id}</option>)}
            </select>
          </Field>
          <Field label="Version ID">
            <input type="number" value={versionId} onChange={(e) => setVersionId(Number(e.target.value))} min={1} required className={INPUT} />
          </Field>
          <Field label="Country">
            <input value={country} onChange={(e) => setCountry(e.target.value.toUpperCase())} maxLength={3} required className={INPUT} />
          </Field>
          <div className="col-span-2">
            <Field label="File (CSV / XLSX / XLS / XML / PDF / JPEG)">
              <input type="file" accept=".csv,.xlsx,.xls,.xml,.pdf,.jpeg,.jpg" ref={fileRef} className="text-sm" />
            </Field>
          </div>
          <div className="col-span-2 flex items-center gap-3">
            <button
              type="button"
              onClick={handleRecommend}
              disabled={recLoading}
              className="px-4 py-2 bg-indigo-600 text-white rounded text-sm hover:bg-indigo-700 disabled:opacity-50"
            >
              {recLoading ? "Analysing..." : "🧠 Get ML Recommendation"}
            </button>
            {recMsg && (
              <span className={`text-xs ${recMsg.startsWith("Error") || recMsg.startsWith("Select") ? "text-red-600" : "text-green-700"}`}>
                {recMsg}
              </span>
            )}
          </div>
          <div className="col-span-2">
            <button type="submit" className="px-4 py-2 bg-purple-600 text-white rounded text-sm hover:bg-purple-700">
              🤖 Run AI Ingestion
            </button>
          </div>
        </form>

        {/* ML Recommendation Result */}
        {recommendation && (
          <div className="mt-5 border border-indigo-200 rounded-lg bg-indigo-50 p-4">
            <h4 className="text-sm font-semibold text-indigo-800 mb-3">ML Selector Recommendation</h4>
            <div className="flex gap-4 mb-3">
              <div className="bg-white border border-indigo-200 rounded px-3 py-2 text-center">
                <p className="text-xs text-gray-500">Recommended Model</p>
                <p className="font-semibold text-indigo-700">{recommendation.recommended_model}</p>
              </div>
              <div className="bg-white border border-indigo-200 rounded px-3 py-2 text-center">
                <p className="text-xs text-gray-500">Recommended Pattern</p>
                <p className="font-semibold text-indigo-700">{recommendation.recommended_pattern.replace("_", " ")}</p>
              </div>
              <div className="bg-white border border-indigo-200 rounded px-3 py-2 text-center">
                <p className="text-xs text-gray-500">Score</p>
                <p className="font-semibold text-indigo-700">{recommendation.predicted_score.toFixed(3)}</p>
              </div>
            </div>
            <p className="text-xs text-gray-500 italic mb-3">{recommendation.note}</p>
            <details className="text-xs">
              <summary className="cursor-pointer text-indigo-700 font-medium mb-2">File profile + full ranking</summary>
              <div className="grid grid-cols-2 gap-4 mt-2">
                <div>
                  <p className="font-medium text-gray-700 mb-1">File Profile</p>
                  <table className="w-full text-xs border">
                    <tbody>
                      {Object.entries(recommendation.profile).map(([k, v]) => (
                        <tr key={k} className="border-b">
                          <td className="px-2 py-1 text-gray-600 font-medium">{k}</td>
                          <td className="px-2 py-1 text-right">{String(v)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
                <div>
                  <p className="font-medium text-gray-700 mb-1">Candidate Ranking</p>
                  <table className="w-full text-xs border">
                    <thead className="bg-gray-100">
                      <tr>
                        <th className="px-2 py-1 text-left">#</th>
                        <th className="px-2 py-1 text-left">Model</th>
                        <th className="px-2 py-1 text-left">Pattern</th>
                        <th className="px-2 py-1 text-right">Score</th>
                      </tr>
                    </thead>
                    <tbody>
                      {recommendation.ranking.map((r, i) => (
                        <tr key={i} className={`border-b ${i === 0 ? "bg-indigo-50 font-medium" : ""}`}>
                          <td className="px-2 py-1">{i + 1}</td>
                          <td className="px-2 py-1">{r.ai_model}</td>
                          <td className="px-2 py-1">{r.pattern}</td>
                          <td className="px-2 py-1 text-right">{r.predicted_score.toFixed(4)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </details>
          </div>
        )}

        {/* Job Status */}
        {jobStatus && (
          <div className="mt-6 border-t pt-4">
            <h4 className="text-sm font-medium text-gray-700 mb-2">Job Status</h4>
            <div className={`inline-flex items-center gap-2 px-3 py-1 rounded-full text-sm font-medium ${
              jobStatus.status === "COMPLETED" ? "bg-green-100 text-green-700" :
              jobStatus.status === "FAILED" ? "bg-red-100 text-red-700" :
              "bg-yellow-100 text-yellow-700"
            }`}>
              {polling && <span className="animate-spin">⟳</span>}
              {jobStatus.status}
            </div>
            {jobStatus.error && <p className="mt-2 text-sm text-red-600">{jobStatus.error}</p>}
            {jobStatus.result != null && (
              <pre className="mt-3 bg-gray-50 border rounded p-3 text-xs overflow-auto max-h-64">
                {JSON.stringify(jobStatus.result as object, null, 2)}
              </pre>
            )}
          </div>
        )}
      </section>
    </div>
  );
}

interface RecommendResult {
  recommended_model: string;
  recommended_pattern: string;
  predicted_score: number;
  note: string;
  profile: Record<string, string | number>;
  ranking: { ai_model: string; pattern: string; predicted_score: number }[];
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
