"use client";
import { Fragment, useState, useEffect, useRef } from "react";
import {
  validationApi, transformationApi, dataProcessorApi, fileManagerApi,
  ValidationRule, Transformation, Supplier, SupplierRuleAssociation,
} from "@/lib/api/client";

type Tab = "add-validation" | "add-transformation" | "view-validations" | "view-transformations" | "associate-rules" | "view-associations";
type ParamRow = { name: string; data_type: string; is_required: boolean };
type ParamFieldRow = { field_name: string; type: "INPUT" | "OUTPUT"; index_number: number; param_label: string; is_dataframe: boolean };

const RULE_TYPES = ["SINGLE_FIELD", "MULTI_FIELD", "MULTI_RAW"];
const TRANSFORM_TYPES = ["SINGLE_FIELD", "MULTI_FIELD"];
const DATA_TYPES = ["TEXT", "DECIMAL", "INT", "BOOLEAN", "DATA_FRAME"];
const INPUT = "w-full border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500";
const PARAM_NAME = "flex-1 min-w-0 border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500";
const PARAM_TYPE = "w-28 border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500";

const DEFAULT_IN_PARAM: ParamRow = { name: "", data_type: "TEXT", is_required: true };
const DEFAULT_OUT_PARAM: ParamRow = { name: "value", data_type: "TEXT", is_required: false };

export default function RuleManagementPage() {
  const [tab, setTab] = useState<Tab>("add-validation");
  const [msg, setMsg] = useState("");
  const [rules, setRules] = useState<ValidationRule[]>([]);
  const [transforms, setTransforms] = useState<Transformation[]>([]);
  const [suppliers, setSuppliers] = useState<Supplier[]>([]);

  // Add Validation
  const [ruleKey, setRuleKey] = useState("");
  const [ruleDesc, setRuleDesc] = useState("");
  const [ruleType, setRuleType] = useState("SINGLE_FIELD");
  const [ruleParams, setRuleParams] = useState<ParamRow[]>([{ ...DEFAULT_IN_PARAM }]);
  const ruleFileRef = useRef<HTMLInputElement>(null);

  // Add Transformation
  const [txKey, setTxKey] = useState("");
  const [txDesc, setTxDesc] = useState("");
  const [txType, setTxType] = useState("SINGLE_FIELD");
  const [txInParams, setTxInParams] = useState<ParamRow[]>([{ ...DEFAULT_IN_PARAM }]);
  const [txOutParams, setTxOutParams] = useState<ParamRow[]>([{ ...DEFAULT_OUT_PARAM }]);
  const txFileRef = useRef<HTMLInputElement>(null);

  // View expand
  const [expandedRuleKey, setExpandedRuleKey] = useState<string | null>(null);
  const [expandedTxKey, setExpandedTxKey] = useState<string | null>(null);
  const [ruleScript, setRuleScript] = useState("");
  const [txScript, setTxScript] = useState("");
  const [scriptLoading, setScriptLoading] = useState(false);

  // Associate
  const [assocSupplierId, setAssocSupplierId] = useState<number | "">("");
  const [assocCountry, setAssocCountry] = useState("AUS");
  const [assocIndex, setAssocIndex] = useState(1);
  const [assocType, setAssocType] = useState("VALIDATE");
  const [assocKey, setAssocKey] = useState("");
  const [assocParamFields, setAssocParamFields] = useState<ParamFieldRow[]>([]);

  // View Associations
  const [associations, setAssociations] = useState<SupplierRuleAssociation[]>([]);
  const [assocViewSupplierId, setAssocViewSupplierId] = useState<number | "">("");
  const [assocFilters, setAssocFilters] = useState<Record<string, string>>({});
  const [assocGlobalSearch, setAssocGlobalSearch] = useState("");
  const [assocLoading, setAssocLoading] = useState(false);
  const [assocError, setAssocError] = useState("");

  useEffect(() => {
    if (tab === "view-validations") validationApi.getRules().then(setRules).catch(() => {});
    if (tab === "view-transformations") transformationApi.getTransformations().then(setTransforms).catch(() => {});
    if (tab === "associate-rules") {
      fileManagerApi.getSuppliers().then(setSuppliers).catch(() => {});
      validationApi.getRules().then(setRules).catch(() => {});
      transformationApi.getTransformations().then(setTransforms).catch(() => {});
    }
    if (tab === "view-associations") {
      fileManagerApi.getSuppliers().then(setSuppliers).catch(() => {});
      loadAssociations();
    }
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tab]);

  function loadAssociations(supplierId?: number) {
    setAssocLoading(true);
    setAssocError("");
    dataProcessorApi.listSupplierRules(supplierId)
      .then(data => { setAssociations(data); setAssocError(""); })
      .catch((err: unknown) => { setAssocError((err as Error).message ?? "Failed to load associations"); setAssociations([]); })
      .finally(() => setAssocLoading(false));
  }

  // Enforce single/MULTI_RAW param constraints when type changes
  useEffect(() => {
    if (ruleType === "SINGLE_FIELD") {
      setRuleParams(([first]) => [first ?? { ...DEFAULT_IN_PARAM }]);
    } else if (ruleType === "MULTI_RAW") {
      setRuleParams([{ name: "dataframe_input", data_type: "DATA_FRAME", is_required: true }]);
    }
  }, [ruleType]);

  useEffect(() => {
    if (txType === "SINGLE_FIELD") {
      setTxInParams(([first]) => [first ?? { ...DEFAULT_IN_PARAM }]);
    }
  }, [txType]);

  // Derive field-mapping rows from the selected rule / transformation
  useEffect(() => {
    if (!assocKey) { setAssocParamFields([]); return; }
    if (assocType === "VALIDATE") {
      const rule = rules.find(r => r.rule_key === assocKey);
      if (!rule) { setAssocParamFields([]); return; }
      setAssocParamFields(
        [...rule.inputs]
          .sort((a, b) => a.index_number - b.index_number)
          .map(inp => ({
            field_name: "",
            type: "INPUT" as const,
            index_number: inp.index_number,
            param_label: `${inp.param?.name ?? `param_${inp.index_number}`} (${inp.param?.data_type ?? "?"})`,
            is_dataframe: inp.param?.data_type === "DATA_FRAME",
          }))
      );
    } else {
      const tx = transforms.find(t => t.transformation_key === assocKey);
      if (!tx) { setAssocParamFields([]); return; }
      const inputs: ParamFieldRow[] = [...tx.inputs]
        .sort((a, b) => a.index_number - b.index_number)
        .map(inp => ({
          field_name: "",
          type: "INPUT" as const,
          index_number: inp.index_number,
          param_label: `input[${inp.index_number}]: ${inp.param?.name ?? "?"} (${inp.param?.data_type ?? "?"})`,
          is_dataframe: false,
        }));
      const outputs: ParamFieldRow[] = [...tx.outputs]
        .sort((a, b) => a.index_number - b.index_number)
        .map(out => ({
          field_name: "",
          type: "OUTPUT" as const,
          index_number: out.index_number,
          param_label: `output[${out.index_number}]: ${out.param?.name ?? "?"} (${out.param?.data_type ?? "?"})`,
          is_dataframe: false,
        }));
      setAssocParamFields([...inputs, ...outputs]);
    }
  }, [assocKey, assocType, rules, transforms]);

  async function handleAddRule(e: React.FormEvent) {
    e.preventDefault();
    if (!ruleFileRef.current?.files?.[0]) {
      setMsg("Error: Python script file is required.");
      return;
    }
    const fd = new FormData();
    fd.append("rule_key", ruleKey);
    if (ruleDesc) fd.append("rule_description", ruleDesc);
    fd.append("type", ruleType);
    fd.append("params", JSON.stringify(
      ruleParams.map((p, i) => ({ name: p.name, data_type: p.data_type, is_required: p.is_required, index_number: i }))
    ));
    fd.append("python_file", ruleFileRef.current.files[0]);
    try {
      await validationApi.createRule(fd);
      setMsg("Validation rule created successfully.");
      setRuleKey(""); setRuleDesc(""); setRuleType("SINGLE_FIELD");
      setRuleParams([{ ...DEFAULT_IN_PARAM }]);
      if (ruleFileRef.current) ruleFileRef.current.value = "";
    } catch (err: unknown) { setMsg(`Error: ${(err as Error).message}`); }
  }

  async function handleAddTransform(e: React.FormEvent) {
    e.preventDefault();
    if (!txFileRef.current?.files?.[0]) {
      setMsg("Error: Python script file is required.");
      return;
    }
    const fd = new FormData();
    fd.append("transformation_key", txKey);
    if (txDesc) fd.append("description", txDesc);
    fd.append("type", txType);
    fd.append("input_params", JSON.stringify(
      txInParams.map((p, i) => ({ name: p.name, data_type: p.data_type, is_required: p.is_required, index_number: i }))
    ));
    fd.append("output_params", JSON.stringify(
      txOutParams.map((p, i) => ({ name: p.name, data_type: p.data_type, index_number: i }))
    ));
    fd.append("python_file", txFileRef.current.files[0]);
    try {
      await transformationApi.createTransformation(fd);
      setMsg("Transformation created successfully.");
      setTxKey(""); setTxDesc(""); setTxType("SINGLE_FIELD");
      setTxInParams([{ ...DEFAULT_IN_PARAM }]);
      setTxOutParams([{ ...DEFAULT_OUT_PARAM }]);
      if (txFileRef.current) txFileRef.current.value = "";
    } catch (err: unknown) { setMsg(`Error: ${(err as Error).message}`); }
  }

  function toggleRuleExpand(key: string) {
    if (expandedRuleKey === key) { setExpandedRuleKey(null); setRuleScript(""); return; }
    setExpandedRuleKey(key);
    setScriptLoading(true);
    validationApi.getScript(key)
      .then(r => setRuleScript(r.content))
      .catch(() => setRuleScript("# Could not load script"))
      .finally(() => setScriptLoading(false));
  }

  function toggleTxExpand(key: string) {
    if (expandedTxKey === key) { setExpandedTxKey(null); setTxScript(""); return; }
    setExpandedTxKey(key);
    setScriptLoading(true);
    transformationApi.getScript(key)
      .then(r => setTxScript(r.content))
      .catch(() => setTxScript("# Could not load script"))
      .finally(() => setScriptLoading(false));
  }

  async function handleAssociate(e: React.FormEvent) {
    e.preventDefault();
    if (!assocSupplierId || !assocKey) { setMsg("Error: Please fill all required fields."); return; }

    const missingField = assocParamFields.some(p => !p.is_dataframe && !p.field_name.trim());
    if (missingField) { setMsg("Error: All field mappings must be filled."); return; }

    try {
      const fmSupplier = suppliers.find(s => s.id === Number(assocSupplierId));
      if (!fmSupplier) { setMsg("Error: Supplier not found."); return; }

      const dpList = await dataProcessorApi.getSuppliers();
      let dpSupplier = dpList.find(s => s.supplier_code === fmSupplier.supplier_code);
      if (!dpSupplier) dpSupplier = await dataProcessorApi.createSupplier(fmSupplier.supplier_code);

      // Enforce unique index_number per supplier+country
      const existing = await dataProcessorApi.listSupplierRules(dpSupplier.id);
      const clash = existing.find(
        a => a.country === assocCountry.toUpperCase() && a.index_number === assocIndex
      );
      if (clash) {
        setMsg(`Error: Index ${assocIndex} is already taken by "${clash.key_name}" for this supplier/country. Choose a different index.`);
        return;
      }

      const params = assocParamFields.map(p => ({
        type: p.type,
        field_name: p.is_dataframe ? "dataframe" : p.field_name.trim(),
        index_number: p.index_number,
      }));

      await dataProcessorApi.createSupplierRules({
        supplier_id: dpSupplier.id,
        country: assocCountry.toUpperCase(),
        rules: [{ type: assocType, key_name: assocKey, index_number: assocIndex, is_active: true, params }],
      });
      setMsg("Rule associated successfully.");
      setAssocKey(""); setAssocParamFields([]); setAssocIndex(prev => prev + 1);
    } catch (err: unknown) { setMsg(`Error: ${(err as Error).message}`); }
  }

  const setAssocFilter = (col: string, val: string) =>
    setAssocFilters(prev => ({ ...prev, [col]: val }));

  const filteredAssociations = associations.filter(a => {
    const supplierCode = (suppliers.find(s => s.id === a.supplier_id)?.supplier_code ?? String(a.supplier_id)).toLowerCase();
    // Global search across all visible columns
    if (assocGlobalSearch) {
      const g = assocGlobalSearch.toLowerCase();
      const hit = [supplierCode, a.country, a.type, a.key_name, String(a.index_number), a.is_active ? "yes" : "no"]
        .some(v => v.includes(g));
      if (!hit) return false;
    }
    // Per-column filters
    return Object.entries(assocFilters).every(([col, val]) => {
      if (!val) return true;
      const cell = col === "supplier_id"
        ? supplierCode
        : String((a as unknown as Record<string, unknown>)[col] ?? "").toLowerCase();
      return cell.includes(val.toLowerCase());
    });
  });

  const TABS: { key: Tab; label: string }[] = [
    { key: "add-validation", label: "Add Validation" },
    { key: "add-transformation", label: "Add Transformation" },
    { key: "view-validations", label: "View Validations" },
    { key: "view-transformations", label: "View Transformations" },
    { key: "associate-rules", label: "Associate Rules" },
    { key: "view-associations", label: "View Associations" },
  ];

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-800 mb-4">Rule Management</h2>

      <div className="flex gap-1 border-b mb-6 flex-wrap">
        {TABS.map((t) => (
          <button key={t.key} onClick={() => { setTab(t.key); setMsg(""); setExpandedRuleKey(null); setExpandedTxKey(null); }}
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

      {/* ── Add Validation ─────────────────────────────────────────────────── */}
      {tab === "add-validation" && (
        <form onSubmit={handleAddRule} className="max-w-2xl space-y-5">
          <Field label="Rule Key">
            <input value={ruleKey} onChange={e => setRuleKey(e.target.value)} required placeholder="e.g. not_null_check" className={INPUT} />
          </Field>
          <Field label="Description">
            <textarea value={ruleDesc} onChange={e => setRuleDesc(e.target.value)} rows={2} placeholder="What this rule validates…" className={INPUT} />
          </Field>
          <Field label="Type">
            <select value={ruleType} onChange={e => setRuleType(e.target.value)} className={INPUT}>
              {RULE_TYPES.map(t => <option key={t}>{t}</option>)}
            </select>
          </Field>

          <div>
            <div className="flex items-center justify-between mb-2">
              <label className="text-sm font-medium text-gray-700">Input Parameters</label>
              {ruleType === "MULTI_FIELD" && (
                <button type="button" onClick={() => setRuleParams(p => [...p, { ...DEFAULT_IN_PARAM }])}
                  className="text-xs text-blue-600 hover:underline">+ Add param</button>
              )}
            </div>
            <ParamColumnHeaders showRequired />
            <div className="space-y-2">
              {ruleParams.map((p, i) => (
                <div key={i} className="flex gap-2 items-center">
                  <input value={p.name}
                    onChange={e => setRuleParams(ps => ps.map((x, j) => j === i ? { ...x, name: e.target.value } : x))}
                    placeholder="e.g. text_value" required className={PARAM_NAME} />
                  <select value={p.data_type}
                    onChange={e => setRuleParams(ps => ps.map((x, j) => j === i ? { ...x, data_type: e.target.value } : x))}
                    disabled={ruleType === "MULTI_RAW"} className={PARAM_TYPE}>
                    {DATA_TYPES.map(dt => <option key={dt}>{dt}</option>)}
                  </select>
                  <label className="flex items-center gap-1 text-xs text-gray-600 whitespace-nowrap w-16">
                    <input type="checkbox" checked={p.is_required}
                      onChange={e => setRuleParams(ps => ps.map((x, j) => j === i ? { ...x, is_required: e.target.checked } : x))} />
                    Required
                  </label>
                  {ruleType === "MULTI_FIELD" && ruleParams.length > 1 && (
                    <button type="button" onClick={() => setRuleParams(ps => ps.filter((_, j) => j !== i))}
                      className="text-red-500 text-xs hover:underline shrink-0">✕</button>
                  )}
                </div>
              ))}
            </div>
            {ruleType === "SINGLE_FIELD" && <p className="text-xs text-gray-400 mt-1">SINGLE_FIELD rules have exactly one input parameter.</p>}
            {ruleType === "MULTI_RAW" && <p className="text-xs text-gray-400 mt-1">MULTI_RAW rules receive a DATA_FRAME as input.</p>}
          </div>

          <Field label="Python Script (.py) *">
            <input type="file" accept=".py" ref={ruleFileRef} required className="text-sm" />
            <p className="text-xs text-gray-400 mt-1">File must expose a <code>process(*args)</code> function returning <code>{"{ \"valid\": bool, \"description\": str }"}</code></p>
          </Field>
          <Btn>Create Validation Rule</Btn>
        </form>
      )}

      {/* ── Add Transformation ─────────────────────────────────────────────── */}
      {tab === "add-transformation" && (
        <form onSubmit={handleAddTransform} className="max-w-2xl space-y-5">
          <Field label="Transformation Key">
            <input value={txKey} onChange={e => setTxKey(e.target.value)} required placeholder="e.g. trim" className={INPUT} />
          </Field>
          <Field label="Description">
            <textarea value={txDesc} onChange={e => setTxDesc(e.target.value)} rows={2} placeholder="What this transformation does…" className={INPUT} />
          </Field>
          <Field label="Type">
            <select value={txType} onChange={e => setTxType(e.target.value)} className={INPUT}>
              {TRANSFORM_TYPES.map(t => <option key={t}>{t}</option>)}
            </select>
          </Field>

          <ParamSection
            label="Input Parameters"
            params={txInParams}
            setParams={setTxInParams}
            canAdd={txType === "MULTI_FIELD"}
            showRequired
          />
          <ParamSection
            label="Output Parameters"
            params={txOutParams}
            setParams={setTxOutParams}
            canAdd
            showRequired={false}
          />

          <Field label="Python Script (.py) *">
            <input type="file" accept=".py" ref={txFileRef} required className="text-sm" />
            <p className="text-xs text-gray-400 mt-1">File must expose a <code>process(*args)</code> function returning <code>{"{ \"outputs\": { \"field\": value } }"}</code></p>
          </Field>
          <Btn>Create Transformation</Btn>
        </form>
      )}

      {/* ── View Validations ───────────────────────────────────────────────── */}
      {tab === "view-validations" && (
        <div>
          <button onClick={() => validationApi.getRules().then(setRules).catch(() => {})}
            className="mb-4 px-3 py-1 text-sm bg-gray-100 rounded hover:bg-gray-200">↻ Refresh</button>
          {rules.length === 0 ? (
            <p className="text-gray-500 text-sm">No validation rules found.</p>
          ) : (
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="bg-gray-50 text-left text-xs text-gray-600 uppercase">
                  <th className="p-2 border">ID</th>
                  <th className="p-2 border">Key</th>
                  <th className="p-2 border">Type</th>
                  <th className="p-2 border">Description</th>
                  <th className="p-2 border">Inputs</th>
                  <th className="p-2 border w-24">Code</th>
                </tr>
              </thead>
              <tbody>
                {rules.map(r => (
                  <Fragment key={r.id}>
                    <tr className="hover:bg-blue-50 cursor-pointer" onClick={() => toggleRuleExpand(r.rule_key)}>
                      <td className="p-2 border text-gray-500">{r.id}</td>
                      <td className="p-2 border font-mono font-medium text-blue-700">{r.rule_key}</td>
                      <td className="p-2 border">
                        <span className="px-2 py-0.5 rounded bg-blue-100 text-blue-700 text-xs">{r.type}</span>
                      </td>
                      <td className="p-2 border text-gray-600 max-w-xs">{r.rule_descrtiption ?? <span className="text-gray-300">—</span>}</td>
                      <td className="p-2 border text-gray-500">{r.inputs.length} param{r.inputs.length !== 1 ? "s" : ""}</td>
                      <td className="p-2 border">
                        <button className="text-blue-600 hover:underline text-xs font-medium">
                          {expandedRuleKey === r.rule_key ? "▲ Hide" : "▼ View"}
                        </button>
                      </td>
                    </tr>
                    {expandedRuleKey === r.rule_key && (
                      <tr>
                        <td colSpan={6} className="border bg-gray-50 p-4">
                          <div className="space-y-4">
                            <div>
                              <span className="text-xs font-semibold text-gray-500 uppercase">Description</span>
                              <p className="text-sm text-gray-700 mt-1">{r.rule_descrtiption ?? "No description provided."}</p>
                            </div>
                            {r.inputs.length > 0 && (
                              <div>
                                <span className="text-xs font-semibold text-gray-500 uppercase">Input Parameters</span>
                                <div className="flex gap-2 flex-wrap mt-1">
                                  {r.inputs.map((inp, i) => (
                                    <span key={i} className="px-2 py-1 bg-white border rounded text-xs font-mono">
                                      [{inp.index_number}] {inp.param?.name} <span className="text-gray-400">({inp.param?.data_type})</span>
                                      {inp.is_required && <span className="text-red-400"> *</span>}
                                    </span>
                                  ))}
                                </div>
                              </div>
                            )}
                            <div>
                              <span className="text-xs font-semibold text-gray-500 uppercase">Python Logic</span>
                              {scriptLoading ? (
                                <p className="text-gray-400 text-sm mt-1">Loading…</p>
                              ) : (
                                <pre className="mt-1 bg-gray-900 text-green-400 text-xs p-3 rounded overflow-x-auto whitespace-pre">{ruleScript}</pre>
                              )}
                            </div>
                          </div>
                        </td>
                      </tr>
                    )}
                  </Fragment>
                ))}
              </tbody>
            </table>
          )}
        </div>
      )}

      {/* ── View Transformations ───────────────────────────────────────────── */}
      {tab === "view-transformations" && (
        <div>
          <button onClick={() => transformationApi.getTransformations().then(setTransforms).catch(() => {})}
            className="mb-4 px-3 py-1 text-sm bg-gray-100 rounded hover:bg-gray-200">↻ Refresh</button>
          {transforms.length === 0 ? (
            <p className="text-gray-500 text-sm">No transformations found.</p>
          ) : (
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="bg-gray-50 text-left text-xs text-gray-600 uppercase">
                  <th className="p-2 border">ID</th>
                  <th className="p-2 border">Key</th>
                  <th className="p-2 border">Type</th>
                  <th className="p-2 border">Description</th>
                  <th className="p-2 border">Inputs / Outputs</th>
                  <th className="p-2 border w-24">Code</th>
                </tr>
              </thead>
              <tbody>
                {transforms.map(t => (
                  <Fragment key={t.id}>
                    <tr className="hover:bg-purple-50 cursor-pointer" onClick={() => toggleTxExpand(t.transformation_key)}>
                      <td className="p-2 border text-gray-500">{t.id}</td>
                      <td className="p-2 border font-mono font-medium text-purple-700">{t.transformation_key}</td>
                      <td className="p-2 border">
                        <span className="px-2 py-0.5 rounded bg-purple-100 text-purple-700 text-xs">{t.type}</span>
                      </td>
                      <td className="p-2 border text-gray-600 max-w-xs">{t.descrtiption ?? <span className="text-gray-300">—</span>}</td>
                      <td className="p-2 border text-gray-500 text-xs">
                        {t.inputs.length} in / {t.outputs.length} out
                      </td>
                      <td className="p-2 border">
                        <button className="text-purple-600 hover:underline text-xs font-medium">
                          {expandedTxKey === t.transformation_key ? "▲ Hide" : "▼ View"}
                        </button>
                      </td>
                    </tr>
                    {expandedTxKey === t.transformation_key && (
                      <tr>
                        <td colSpan={6} className="border bg-gray-50 p-4">
                          <div className="space-y-4">
                            <div>
                              <span className="text-xs font-semibold text-gray-500 uppercase">Description</span>
                              <p className="text-sm text-gray-700 mt-1">{t.descrtiption ?? "No description provided."}</p>
                            </div>
                            {t.inputs.length > 0 && (
                              <div>
                                <span className="text-xs font-semibold text-gray-500 uppercase">Input Parameters</span>
                                <div className="flex gap-2 flex-wrap mt-1">
                                  {t.inputs.map((inp, i) => (
                                    <span key={i} className="px-2 py-1 bg-white border rounded text-xs font-mono">
                                      [{inp.index_number}] {inp.param?.name} <span className="text-gray-400">({inp.param?.data_type})</span>
                                      {inp.is_required && <span className="text-red-400"> *</span>}
                                    </span>
                                  ))}
                                </div>
                              </div>
                            )}
                            {t.outputs.length > 0 && (
                              <div>
                                <span className="text-xs font-semibold text-gray-500 uppercase">Output Parameters</span>
                                <div className="flex gap-2 flex-wrap mt-1">
                                  {t.outputs.map((out, i) => (
                                    <span key={i} className="px-2 py-1 bg-white border border-purple-200 rounded text-xs font-mono">
                                      [{out.index_number}] {out.param?.name} <span className="text-gray-400">({out.param?.data_type})</span>
                                    </span>
                                  ))}
                                </div>
                              </div>
                            )}
                            <div>
                              <span className="text-xs font-semibold text-gray-500 uppercase">Python Logic</span>
                              {scriptLoading ? (
                                <p className="text-gray-400 text-sm mt-1">Loading…</p>
                              ) : (
                                <pre className="mt-1 bg-gray-900 text-green-400 text-xs p-3 rounded overflow-x-auto whitespace-pre">{txScript}</pre>
                              )}
                            </div>
                          </div>
                        </td>
                      </tr>
                    )}
                  </Fragment>
                ))}
              </tbody>
            </table>
          )}
        </div>
      )}

      {/* ── Associate Rules ────────────────────────────────────────────────── */}
      {tab === "associate-rules" && (
        <form onSubmit={handleAssociate} className="max-w-2xl space-y-4">
          <Field label="Supplier">
            <select value={assocSupplierId} onChange={e => setAssocSupplierId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select supplier</option>
              {suppliers.map(s => <option key={s.id} value={s.id}>{s.supplier_code}</option>)}
            </select>
            {suppliers.length === 0 && (
              <p className="text-xs text-amber-600 mt-1">No suppliers found. Create one in Batch Manager first.</p>
            )}
          </Field>
          <Field label="Country Code">
            <input value={assocCountry} onChange={e => setAssocCountry(e.target.value.toUpperCase())} required maxLength={3}
              placeholder="e.g. AUS" className={INPUT} />
          </Field>
          <Field label="Type">
            <select value={assocType} onChange={e => { setAssocType(e.target.value); setAssocKey(""); }} className={INPUT}>
              <option value="VALIDATE">VALIDATE</option>
              <option value="TRANSFORM">TRANSFORM</option>
            </select>
          </Field>
          <Field label={assocType === "VALIDATE" ? "Validation Rule" : "Transformation"}>
            <SearchableSelect
              value={assocKey}
              onChange={setAssocKey}
              placeholder={`Search ${assocType === "VALIDATE" ? "rules" : "transformations"}…`}
              options={
                assocType === "VALIDATE"
                  ? rules.map(r => ({ value: r.rule_key, label: r.rule_key }))
                  : transforms.map(t => ({ value: t.transformation_key, label: t.transformation_key }))
              }
            />
          </Field>

          {/* ── Field mappings ────────────────────────────────────────────── */}
          {assocParamFields.length > 0 && (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Field Mappings
                <span className="ml-1 text-xs font-normal text-gray-400">— map each rule param to a CSV column</span>
              </label>
              <div className="space-y-2">
                {assocParamFields.map((pf, i) => (
                  <div key={i} className="flex items-center gap-2">
                    <span className={`text-xs font-mono px-2 py-1.5 rounded shrink-0 w-52 truncate ${
                      pf.type === "OUTPUT"
                        ? "bg-purple-50 text-purple-700 border border-purple-200"
                        : "bg-blue-50 text-blue-700 border border-blue-200"
                    }`} title={pf.param_label}>
                      {pf.type === "OUTPUT" ? "↳ " : ""}{pf.param_label}
                    </span>
                    <span className="text-gray-400 text-sm shrink-0">→</span>
                    {pf.is_dataframe ? (
                      <span className="flex-1 px-3 py-2 bg-gray-50 border rounded text-sm text-gray-400 italic">
                        entire dataset (no field needed)
                      </span>
                    ) : (
                      <input
                        value={pf.field_name}
                        onChange={e => setAssocParamFields(prev =>
                          prev.map((x, j) => j === i ? { ...x, field_name: e.target.value } : x)
                        )}
                        placeholder="e.g. revenue"
                        required
                        className={`${INPUT} flex-1`}
                      />
                    )}
                  </div>
                ))}
              </div>
              <p className="text-xs text-gray-400 mt-1">Use the exact column name from the CSV (lowercase, underscores).</p>
            </div>
          )}

          <Field label="Index (execution order)">
            <input type="number" value={assocIndex} onChange={e => setAssocIndex(Number(e.target.value))} min={1} required className={INPUT} />
            <p className="text-xs text-gray-400 mt-1">Must be unique per supplier + country. Lower index runs first.</p>
          </Field>
          <Btn>Associate Rule</Btn>
        </form>
      )}

      {/* ── View Associations ──────────────────────────────────────────────── */}
      {tab === "view-associations" && (
        <div>
          {/* Toolbar */}
          <div className="flex flex-wrap gap-3 items-end mb-4">
            {/* Global search */}
            <div className="flex-1 min-w-[200px]">
              <label className="block text-xs text-gray-500 mb-1">Search</label>
              <input
                value={assocGlobalSearch}
                onChange={e => setAssocGlobalSearch(e.target.value)}
                placeholder="Search supplier, country, type, key name…"
                className={INPUT}
              />
            </div>
            {/* Supplier scope filter */}
            <div className="w-48">
              <label className="block text-xs text-gray-500 mb-1">Supplier scope</label>
              <select
                value={assocViewSupplierId}
                onChange={e => setAssocViewSupplierId(e.target.value ? Number(e.target.value) : "")}
                className={INPUT}
              >
                <option value="">All Suppliers</option>
                {suppliers.map(s => <option key={s.id} value={s.id}>{s.supplier_code}</option>)}
              </select>
            </div>
            <div className="flex gap-2 items-end">
              <button
                type="button"
                onClick={() => {
                  setAssocGlobalSearch("");
                  setAssocFilters({});
                  loadAssociations(assocViewSupplierId !== "" ? Number(assocViewSupplierId) : undefined);
                }}
                className="px-4 py-2 bg-blue-600 text-white text-sm rounded hover:bg-blue-700"
              >
                Load
              </button>
              <button
                type="button"
                onClick={() => loadAssociations(assocViewSupplierId !== "" ? Number(assocViewSupplierId) : undefined)}
                className="px-3 py-2 bg-gray-100 text-sm rounded hover:bg-gray-200"
              >
                ↻
              </button>
            </div>
            {associations.length > 0 && (
              <span className="text-xs text-gray-400 self-center">
                {filteredAssociations.length} / {associations.length} rows
              </span>
            )}
          </div>

          {/* Error */}
          {assocError && (
            <div className="mb-4 px-4 py-2 rounded text-sm bg-red-50 text-red-700">
              {assocError}
            </div>
          )}

          {assocLoading ? (
            <p className="text-gray-400 text-sm">Loading…</p>
          ) : associations.length === 0 && !assocError ? (
            <p className="text-gray-500 text-sm">No associations found. Click Load to fetch data.</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  {/* Per-column filter row */}
                  <tr className="bg-blue-50">
                    <th className="p-1 border-b border-x border-t">
                      <input value={assocFilters.id ?? ""} onChange={e => setAssocFilter("id", e.target.value)}
                        placeholder="ID…" className="w-full px-2 py-1 text-xs font-normal border rounded focus:outline-none focus:ring-1 focus:ring-blue-400" />
                    </th>
                    <th className="p-1 border">
                      <input value={assocFilters.supplier_id ?? ""} onChange={e => setAssocFilter("supplier_id", e.target.value)}
                        placeholder="Supplier…" className="w-full px-2 py-1 text-xs font-normal border rounded focus:outline-none focus:ring-1 focus:ring-blue-400" />
                    </th>
                    <th className="p-1 border">
                      <input value={assocFilters.country ?? ""} onChange={e => setAssocFilter("country", e.target.value)}
                        placeholder="Country…" className="w-full px-2 py-1 text-xs font-normal border rounded focus:outline-none focus:ring-1 focus:ring-blue-400" />
                    </th>
                    <th className="p-1 border">
                      <input value={assocFilters.type ?? ""} onChange={e => setAssocFilter("type", e.target.value)}
                        placeholder="Type…" className="w-full px-2 py-1 text-xs font-normal border rounded focus:outline-none focus:ring-1 focus:ring-blue-400" />
                    </th>
                    <th className="p-1 border">
                      <input value={assocFilters.key_name ?? ""} onChange={e => setAssocFilter("key_name", e.target.value)}
                        placeholder="Key name…" className="w-full px-2 py-1 text-xs font-normal border rounded focus:outline-none focus:ring-1 focus:ring-blue-400" />
                    </th>
                    <th className="p-1 border">
                      <input value={assocFilters.index_number ?? ""} onChange={e => setAssocFilter("index_number", e.target.value)}
                        placeholder="Index…" className="w-full px-2 py-1 text-xs font-normal border rounded focus:outline-none focus:ring-1 focus:ring-blue-400" />
                    </th>
                    <th className="p-1 border">
                      <input value={assocFilters.is_active ?? ""} onChange={e => setAssocFilter("is_active", e.target.value)}
                        placeholder="yes / no…" className="w-full px-2 py-1 text-xs font-normal border rounded focus:outline-none focus:ring-1 focus:ring-blue-400" />
                    </th>
                    <th className="p-1 border" />
                  </tr>
                  {/* Column headers */}
                  <tr className="bg-gray-50 text-left text-xs text-gray-600 uppercase tracking-wide">
                    <th className="p-2 border w-12">ID</th>
                    <th className="p-2 border">Supplier</th>
                    <th className="p-2 border w-24">Country</th>
                    <th className="p-2 border w-28">Type</th>
                    <th className="p-2 border">Key Name</th>
                    <th className="p-2 border w-16 text-center">Index</th>
                    <th className="p-2 border w-16 text-center">Active</th>
                    <th className="p-2 border w-28">Created</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredAssociations.length === 0 ? (
                    <tr>
                      <td colSpan={8} className="p-4 text-center text-gray-400 text-sm border">
                        No rows match the current filters.
                      </td>
                    </tr>
                  ) : (
                    filteredAssociations.map(a => (
                      <tr key={a.id} className="hover:bg-gray-50 border-b">
                        <td className="p-2 border text-gray-400 text-xs">{a.id}</td>
                        <td className="p-2 border font-medium text-gray-700">
                          {suppliers.find(s => s.id === a.supplier_id)?.supplier_code ?? a.supplier_id}
                        </td>
                        <td className="p-2 border text-gray-600">{a.country}</td>
                        <td className="p-2 border">
                          <span className={`px-2 py-0.5 rounded text-xs font-medium ${
                            a.type === "VALIDATE" ? "bg-blue-100 text-blue-700" : "bg-purple-100 text-purple-700"
                          }`}>{a.type}</span>
                        </td>
                        <td className="p-2 border font-mono text-sm text-gray-800">{a.key_name}</td>
                        <td className="p-2 border text-center text-gray-600">{a.index_number}</td>
                        <td className="p-2 border text-center">
                          <span className={`px-1.5 py-0.5 rounded text-xs ${
                            a.is_active ? "bg-green-100 text-green-700" : "bg-gray-100 text-gray-500"
                          }`}>
                            {a.is_active ? "Yes" : "No"}
                          </span>
                        </td>
                        <td className="p-2 border text-gray-400 text-xs">
                          {a.created_at ? new Date(a.created_at).toLocaleDateString() : "—"}
                        </td>
                      </tr>
                    ))
                  )}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

// ── Shared sub-components ───────────────────────────────────────────────────

function ParamColumnHeaders({ showRequired }: { showRequired: boolean }) {
  return (
    <div className="flex gap-2 items-center text-xs text-gray-400 font-medium mb-1 px-0.5">
      <span className="flex-1">Parameter Name</span>
      <span className="w-28">Data Type</span>
      {showRequired && <span className="w-16 text-center">Required</span>}
      <span className="w-6" />
    </div>
  );
}

function ParamSection({ label, params, setParams, canAdd, showRequired }: {
  label: string;
  params: ParamRow[];
  setParams: React.Dispatch<React.SetStateAction<ParamRow[]>>;
  canAdd: boolean;
  showRequired: boolean;
}) {
  return (
    <div>
      <div className="flex items-center justify-between mb-2">
        <label className="text-sm font-medium text-gray-700">{label}</label>
        {canAdd && (
          <button type="button" onClick={() => setParams(p => [...p, { name: "", data_type: "TEXT", is_required: false }])}
            className="text-xs text-blue-600 hover:underline">+ Add</button>
        )}
      </div>
      <ParamColumnHeaders showRequired={showRequired} />
      <div className="space-y-2">
        {params.map((p, i) => (
          <div key={i} className="flex gap-2 items-center">
            <input value={p.name}
              onChange={e => setParams(ps => ps.map((x, j) => j === i ? { ...x, name: e.target.value } : x))}
              placeholder="e.g. text_value" required className={PARAM_NAME}
            />
            <select value={p.data_type}
              onChange={e => setParams(ps => ps.map((x, j) => j === i ? { ...x, data_type: e.target.value } : x))}
              className={PARAM_TYPE}>
              {DATA_TYPES.map(dt => <option key={dt}>{dt}</option>)}
            </select>
            {showRequired && (
              <label className="flex items-center gap-1 text-xs text-gray-600 whitespace-nowrap w-16">
                <input type="checkbox" checked={p.is_required}
                  onChange={e => setParams(ps => ps.map((x, j) => j === i ? { ...x, is_required: e.target.checked } : x))} />
                Req
              </label>
            )}
            {params.length > 1 && (
              <button type="button" onClick={() => setParams(ps => ps.filter((_, j) => j !== i))}
                className="text-red-500 text-xs hover:underline shrink-0 w-6">✕</button>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}

function SearchableSelect({ options, value, onChange, placeholder }: {
  options: { value: string; label: string }[];
  value: string;
  onChange: (v: string) => void;
  placeholder?: string;
}) {
  const [search, setSearch] = useState("");
  const [open, setOpen] = useState(false);

  const filtered = options.filter(o =>
    o.label.toLowerCase().includes(search.toLowerCase())
  );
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
          {filtered.length === 0 ? (
            <div className="px-3 py-2 text-sm text-gray-400">No results</div>
          ) : (
            filtered.map(o => (
              <button
                key={o.value}
                type="button"
                onMouseDown={() => { onChange(o.value); setOpen(false); }}
                className={`w-full text-left px-3 py-2 text-sm hover:bg-blue-50 hover:text-blue-700 font-mono ${
                  o.value === value ? "bg-blue-50 text-blue-700 font-medium" : "text-gray-800"
                }`}
              >
                {o.label}
              </button>
            ))
          )}
        </div>
      )}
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
