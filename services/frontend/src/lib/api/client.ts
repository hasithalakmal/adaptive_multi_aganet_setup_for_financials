async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...options?.headers },
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail ?? "Request failed");
  }
  return res.json() as Promise<T>;
}

// ── File Manager (via BFF) ──────────────────────────────────────────────────

export const fileManagerApi = {
  getSuppliers: () => request<Supplier[]>("/api/bff/file-manager/suppliers"),
  createSupplier: (name: string) =>
    request<Supplier>("/api/bff/file-manager/suppliers", {
      method: "POST",
      body: JSON.stringify({ supplier_name: name }),
    }),
  getBatches: (supplierId?: number) =>
    request<SupplierBatch[]>(
      `/api/bff/file-manager/batches${supplierId ? `?supplier_id=${supplierId}` : ""}`
    ),
  createBatch: (body: { supplier_batch_id: string; supplier_id: number }) =>
    request<SupplierBatch>("/api/bff/file-manager/batches", {
      method: "POST",
      body: JSON.stringify(body),
    }),
  uploadFile: (formData: FormData) =>
    fetch("/api/bff/file-manager/upload", { method: "POST", body: formData }).then((r) => r.json()),
};

// ── Validation Service (via BFF) ────────────────────────────────────────────

export const validationApi = {
  getRules: () => request<ValidationRule[]>("/api/bff/validation/rules"),
  createRule: (body: unknown) =>
    request<ValidationRule>("/api/bff/validation/rules", {
      method: "POST",
      body: JSON.stringify(body),
    }),
  uploadRuleScript: (formData: FormData) =>
    fetch("/api/bff/validation/rules/upload-script", { method: "POST", body: formData }).then((r) => r.json()),
};

// ── Transformation Service (via BFF) ────────────────────────────────────────

export const transformationApi = {
  getTransformations: () => request<Transformation[]>("/api/bff/transformation/transformations"),
  createTransformation: (body: unknown) =>
    request<Transformation>("/api/bff/transformation/transformations", {
      method: "POST",
      body: JSON.stringify(body),
    }),
  uploadTransformScript: (formData: FormData) =>
    fetch("/api/bff/transformation/transformations/upload-script", { method: "POST", body: formData }).then((r) => r.json()),
};

// ── Data Processor (via BFF) ────────────────────────────────────────────────

export const dataProcessorApi = {
  getSuppliers: () => request<Supplier[]>("/api/bff/data-processor/suppliers"),
  createSupplier: (name: string) =>
    request<Supplier>("/api/bff/data-processor/suppliers", {
      method: "POST",
      body: JSON.stringify({ supplier_name: name }),
    }),
  createSupplierRules: (body: unknown) =>
    request("/api/bff/data-processor/supplier-rules", {
      method: "POST",
      body: JSON.stringify(body),
    }),
  getSupplierRules: (supplierId: number, country: string) =>
    request(`/api/bff/data-processor/supplier-rules/${supplierId}/${country}`),
  process: (supplierBatchId: number, versionId: number) =>
    request<ProcessResult>("/api/bff/data-processor/process", {
      method: "POST",
      body: JSON.stringify({ supplier_batch_id: supplierBatchId, version_id: versionId }),
    }),
  processCorrection: (supplierBatchId: number, versionId: number) =>
    request("/api/bff/data-processor/process-correction", {
      method: "POST",
      body: JSON.stringify({ supplier_batch_id: supplierBatchId, version_id: versionId }),
    }),
  getResults: (supplierBatchId: number, versionId: number, page = 1) =>
    request<PaginatedResponse>(`/api/bff/data-processor/results/${supplierBatchId}/${versionId}?page=${page}`),
  getCleanData: (supplierBatchId: number, versionId: number, page = 1) =>
    request<PaginatedResponse>(`/api/bff/data-processor/clean-data/${supplierBatchId}/${versionId}?page=${page}`),
  getQuarantineData: (supplierBatchId: number, versionId: number, page = 1) =>
    request<PaginatedResponse>(`/api/bff/data-processor/quarantine-data/${supplierBatchId}/${versionId}?page=${page}`),
  publish: (supplierBatchId: number) =>
    request("/api/bff/data-processor/publish", {
      method: "PUT",
      body: JSON.stringify({ supplier_batch_id: supplierBatchId }),
    }),
};

// ── Multi-Agent Module (via BFF) ─────────────────────────────────────────────

export const multiAgentApi = {
  getConfig: () => request<AgentConfig>("/api/bff/multi-agent/config"),
  updateConfig: (body: Partial<AgentConfig>) =>
    request<AgentConfig>("/api/bff/multi-agent/config", {
      method: "PUT",
      body: JSON.stringify(body),
    }),
  startIngest: (body: unknown) =>
    request<{ job_id: string; status: string }>("/api/bff/multi-agent/ingest", {
      method: "POST",
      body: JSON.stringify(body),
    }),
  getIngestStatus: (jobId: string) =>
    request<{ job_id: string; status: string; result?: unknown; error?: string }>(
      `/api/bff/multi-agent/ingest/status/${jobId}`
    ),
};

// ── Types ───────────────────────────────────────────────────────────────────

export interface Supplier {
  id: number;
  supplier_code: string;
}

export interface SupplierBatch {
  id: number;
  supplier_batch_id: string;
  supplier_id: number;
  country?: string;
  created_at?: string;
}

export interface ValidationRule {
  id: number;
  rule_key: string;
  rule_name: string;
  type: string;
  description?: string;
}

export interface Transformation {
  id: number;
  transformation_key: string;
  transformation_name: string;
  type: string;
  description?: string;
}

export interface ProcessResult {
  supplier_batch_id: number;
  version_id: number;
  total_records: number;
  cleaned_count: number;
  quarantine_count: number;
  cleaned_percentage: number;
  quarantine_percentage: number;
  error_breakdown: { field_name: string; error_count: number; percentage: number }[];
}

export interface PaginatedResponse {
  total: number;
  page: number;
  page_size: number;
  records: Record<string, unknown>[];
}

export interface AgentConfig {
  agent_type: string;
  communication_method: string;
  ollama_base_url: string;
  ollama_model: string;
  groq_model: string;
}
