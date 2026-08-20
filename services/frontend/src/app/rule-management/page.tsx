"use client";
import { useState, useEffect, useRef } from "react";
import { validationApi, transformationApi, dataProcessorApi, ValidationRule, Transformation } from "@/lib/api/client";
import DataTable from "@/components/tables/DataTable";
import { ColumnDef } from "@tanstack/react-table";

type Tab = "add-validation" | "add-transformation" | "view-validations" | "view-transformations" | "associate-rules";

const RULE_TYPES = ["SINGLE_FIELD", "MULTI_FIELD", "MULTI_RAW"];
const TRANSFORM_TYPES = ["SINGLE_FIELD", "MULTI_FIELD"];

export default function RuleManagementPage() {
  const [tab, setTab] = useState<Tab>("add-validation");
  const [rules, setRules] = useState<ValidationRule[]>([]);
  const [transforms, setTransforms] = useState<Transformation[]>([]);
  const [msg, setMsg] = useState("");

  // Form states
  const [ruleKey, setRuleKey] = useState("");
  const [ruleName, setRuleName] = useState("");
  const [ruleType, setRuleType] = useState("SINGLE_FIELD");
  const [ruleDesc, setRuleDesc] = useState("");
  const ruleFileRef = useRef<HTMLInputElement>(null);

  const [txKey, setTxKey] = useState("");
  const [txName, setTxName] = useState("");
  const [txType, setTxType] = useState("SINGLE_FIELD");
  const [txDesc, setTxDesc] = useState("");
  const txFileRef = useRef<HTMLInputElement>(null);

  // Associate rules
  const [suppliers, setSuppliers] = useState<{ id: number; supplier_code: string }[]>([]);
  const [assocSupplierId, setAssocSupplierId] = useState<number | "">("");
  const [assocCountry, setAssocCountry] = useState("AU");
  const [assocIndex, setAssocIndex] = useState(1);
  const [assocType, setAssocType] = useState("VALIDATE");
  const [assocKey, setAssocKey] = useState("");

  useEffect(() => {
    if (tab === "view-validations") validationApi.getRules().then(setRules).catch(() => {});
    if (tab === "view-transformations") transformationApi.getTransformations().then(setTransforms).catch(() => {});
    if (tab === "associate-rules") {
      dataProcessorApi.getSuppliers().then(setSuppliers).catch(() => {});
      validationApi.getRules().then(setRules).catch(() => {});
      transformationApi.getTransformations().then(setTransforms).catch(() => {});
    }
  }, [tab]);

  async function handleAddRule(e: React.FormEvent) {
    e.preventDefault();
    try {
      await validationApi.createRule({ rule_key: ruleKey, rule_name: ruleName, type: ruleType, description: ruleDesc });
      if (ruleFileRef.current?.files?.[0]) {
        const fd = new FormData();
        fd.append("rule_key", ruleKey);
        fd.append("file", ruleFileRef.current.files[0]);
        await validationApi.uploadRuleScript(fd);
      }
      setMsg("Validation rule created.");
      setRuleKey(""); setRuleName(""); setRuleDesc("");
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handleAddTransform(e: React.FormEvent) {
    e.preventDefault();
    try {
      await transformationApi.createTransformation({ transformation_key: txKey, transformation_name: txName, type: txType, description: txDesc });
      if (txFileRef.current?.files?.[0]) {
        const fd = new FormData();
        fd.append("transformation_key", txKey);
        fd.append("file", txFileRef.current.files[0]);
        await transformationApi.uploadTransformScript(fd);
      }
      setMsg("Transformation created.");
      setTxKey(""); setTxName(""); setTxDesc("");
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  async function handleAssociate(e: React.FormEvent) {
    e.preventDefault();
    try {
      await dataProcessorApi.createSupplierRules({
        supplier_id: assocSupplierId,
        country: assocCountry,
        rules: [{ type: assocType, key_name: assocKey, index_number: assocIndex, is_active: true, params: [] }],
      });
      setMsg("Rule associated successfully.");
    } catch (err: unknown) {
      setMsg(`Error: ${(err as Error).message}`);
    }
  }

  const ruleColumns: ColumnDef<ValidationRule, unknown>[] = [
    { accessorKey: "id", header: "ID" },
    { accessorKey: "rule_key", header: "Key" },
    { accessorKey: "rule_name", header: "Name" },
    { accessorKey: "type", header: "Type" },
    { accessorKey: "description", header: "Description" },
  ];

  const txColumns: ColumnDef<Transformation, unknown>[] = [
    { accessorKey: "id", header: "ID" },
    { accessorKey: "transformation_key", header: "Key" },
    { accessorKey: "transformation_name", header: "Name" },
    { accessorKey: "type", header: "Type" },
    { accessorKey: "description", header: "Description" },
  ];

  const TABS: { key: Tab; label: string }[] = [
    { key: "add-validation", label: "Add Validation" },
    { key: "add-transformation", label: "Add Transformation" },
    { key: "view-validations", label: "View Validations" },
    { key: "view-transformations", label: "View Transformations" },
    { key: "associate-rules", label: "Associate Rules" },
  ];

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-800 mb-4">Rule Management</h2>

      <div className="flex gap-1 border-b mb-6 flex-wrap">
        {TABS.map((t) => (
          <button
            key={t.key}
            onClick={() => { setTab(t.key); setMsg(""); }}
            className={`px-4 py-2 text-sm font-medium border-b-2 -mb-px transition-colors ${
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

      {tab === "add-validation" && (
        <form onSubmit={handleAddRule} className="max-w-md space-y-4">
          <Field label="Rule Key"><input value={ruleKey} onChange={(e) => setRuleKey(e.target.value)} required className={INPUT} /></Field>
          <Field label="Rule Name"><input value={ruleName} onChange={(e) => setRuleName(e.target.value)} required className={INPUT} /></Field>
          <Field label="Type">
            <select value={ruleType} onChange={(e) => setRuleType(e.target.value)} className={INPUT}>
              {RULE_TYPES.map((t) => <option key={t}>{t}</option>)}
            </select>
          </Field>
          <Field label="Description"><textarea value={ruleDesc} onChange={(e) => setRuleDesc(e.target.value)} className={INPUT} rows={2} /></Field>
          <Field label="Python Script (.py)"><input type="file" accept=".py" ref={ruleFileRef} className="text-sm" /></Field>
          <Btn>Create Validation Rule</Btn>
        </form>
      )}

      {tab === "add-transformation" && (
        <form onSubmit={handleAddTransform} className="max-w-md space-y-4">
          <Field label="Transformation Key"><input value={txKey} onChange={(e) => setTxKey(e.target.value)} required className={INPUT} /></Field>
          <Field label="Transformation Name"><input value={txName} onChange={(e) => setTxName(e.target.value)} required className={INPUT} /></Field>
          <Field label="Type">
            <select value={txType} onChange={(e) => setTxType(e.target.value)} className={INPUT}>
              {TRANSFORM_TYPES.map((t) => <option key={t}>{t}</option>)}
            </select>
          </Field>
          <Field label="Description"><textarea value={txDesc} onChange={(e) => setTxDesc(e.target.value)} className={INPUT} rows={2} /></Field>
          <Field label="Python Script (.py)"><input type="file" accept=".py" ref={txFileRef} className="text-sm" /></Field>
          <Btn>Create Transformation</Btn>
        </form>
      )}

      {tab === "view-validations" && <DataTable data={rules} columns={ruleColumns} />}

      {tab === "view-transformations" && <DataTable data={transforms} columns={txColumns} />}

      {tab === "associate-rules" && (
        <form onSubmit={handleAssociate} className="max-w-md space-y-4">
          <Field label="Supplier">
            <select value={assocSupplierId} onChange={(e) => setAssocSupplierId(Number(e.target.value))} required className={INPUT}>
              <option value="">Select supplier</option>
              {suppliers.map((s) => <option key={s.id} value={s.id}>{s.supplier_code}</option>)}
            </select>
          </Field>
          <Field label="Country"><input value={assocCountry} onChange={(e) => setAssocCountry(e.target.value.toUpperCase())} required maxLength={2} className={INPUT} /></Field>
          <Field label="Type">
            <select value={assocType} onChange={(e) => setAssocType(e.target.value)} className={INPUT}>
              <option value="VALIDATE">VALIDATE</option>
              <option value="TRANSFORM">TRANSFORM</option>
            </select>
          </Field>
          <Field label="Rule / Transform Key">
            <select value={assocKey} onChange={(e) => setAssocKey(e.target.value)} required className={INPUT}>
              <option value="">Select key</option>
              {assocType === "VALIDATE"
                ? rules.map((r) => <option key={r.id} value={r.rule_key}>{r.rule_key}</option>)
                : transforms.map((t) => <option key={t.id} value={t.transformation_key}>{t.transformation_key}</option>)}
            </select>
          </Field>
          <Field label="Index Number">
            <input type="number" value={assocIndex} onChange={(e) => setAssocIndex(Number(e.target.value))} min={1} required className={INPUT} />
          </Field>
          <Btn>Associate Rule</Btn>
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
