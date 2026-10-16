# Model Selection Guide — AI Ingestion (Groq + Ollama)

This guide recommends which LLMs to use for the **AI ingestion** stage of the ESU
pipeline (rule discovery, rule→field mapping, and gold-zone field mapping). It covers
Groq-hosted models and the local Ollama model, with prices, capabilities, and the
reasoning behind each pick. **Claude is intentionally excluded** here.

> Prices are Groq's published per-token rates (USD per 1M tokens) at the time of
> writing. Groq can change these — treat the dollar figures as "order of magnitude,"
> not contract values. Ollama runs on your Mac, so it is always **$0**.

---

## 1. What our workload actually looks like

Understanding the workload is what makes model choice easy — our AI calls are **small
and structured**, not long-form generation:

| Property | Reality in this pipeline |
|---|---|
| Schema inference | Done by **pandas**, not the LLM (0 tokens). |
| Per-agent input | A compact JSON schema + a slimmed rule list (~20 rules max). |
| Per-agent output | Small compact JSON (mappings / rule specs). Typically **150–400 output tokens**. |
| Calls per ingestion run | **3–4** (rule-discovery, rule-mapper, field-mapping, +planner for the `planner` pattern). |
| Reasoning difficulty | Moderate: "which of these rules apply to this column," "map this column to a gold field." Needs a capable instruction-follower, **not** a frontier model. |

**Implication:** output tokens are few, so a model's **output price** matters less than
usual, and even "expensive" models cost only a few dollars for the entire study. The
real differentiators are **instruction-following quality** (does it return clean JSON?)
and **speed**.

---

## 2. Model comparison

### Groq-hosted models (available on your key)

| Model | Family | Input $/1M | Output $/1M | Context | Speed | Capability for our task |
|---|---|---:|---:|---:|---|---|
| `openai/gpt-oss-20b` | OpenAI OSS (20B) | **$0.075** | **$0.30** | 131K | ~1000 tok/s 🔥 | Strong JSON formatting, very fast, cheapest. Our **budget workhorse**. |
| `openai/gpt-oss-120b` | OpenAI OSS (120B) | $0.15 | $0.60 | 131K | ~500 tok/s | Best reasoning of the group; cleaner rule-mapping decisions. Our **quality pick**. |
| `qwen/qwen3.8-27b` | Qwen / Alibaba (27B) | $0.80 | **$4.00** | 131K | ~450 tok/s | Good quality, **different model family** (useful for comparison), but output tokens are ~13× pricier than gpt-oss-20b. *Preview model.* |
| `qwen/qwen3.6-27b` | Qwen / Alibaba (27B) | ~preview | ~preview | 131K | ~450 tok/s | Older Qwen preview. Use `3.8` instead unless you specifically want to compare Qwen versions. |

### Local model (Ollama, on your Mac)

| Model | Params | Input $/1M | Output $/1M | Capability for our task |
|---|---|---:|---:|---|
| `llama3.1:8b` (installed) | 8B | **$0** | **$0** | Free, private, no rate limits. Weakest at strict JSON — sometimes wraps output or adds prose (we handle this with a robust JSON extractor). Good **free baseline**, not a quality leader. |

> ⚠️ **Config mismatch to fix:** your `.env` sets `OLLAMA_MODEL=llama3.2`, but the only
> model actually pulled is `llama3.1:8b`. Either `ollama pull llama3.2` or change
> `.env` to `OLLAMA_MODEL=llama3.1:8b` so they agree.

---

## 3. Why these, and what to pick

Your goals were: **a few good Groq models, include a very cheap one, and keep the local
Ollama model.** That maps naturally to three tiers:

- **Cheapest / fastest → `openai/gpt-oss-20b`.** At $0.075 / $0.30 it's the cheapest
  Groq text model you have, *and* the fastest (~1000 tok/s). For small structured JSON
  it's more than capable. This is your "very cheap model."
- **Best quality → `openai/gpt-oss-120b`.** Only 2× the price of the 20B (still pennies
  overall) and noticeably better at the judgment calls (which rules apply, correct
  gold-zone field). Worth it for the "premium" row in your comparison.
- **Free local baseline → `ollama llama3.1:8b`.** Zero cost, fully offline, shows how a
  small local model compares to hosted ones — a meaningful axis for your dissertation.

**Qwen** is optional: include `qwen/qwen3.8-27b` only if you want a **third model family**
in the comparison (OpenAI-OSS vs Qwen vs Llama-local). It's the priciest on output, but
because our outputs are tiny the total is still only a few dollars.

### Recommended 3-model lineup (no Claude)

| Slot | Model | Role | Why |
|---|---|---|---|
| **Cheap** | `openai/gpt-oss-20b` | Budget + speed | Cheapest, fastest, solid JSON |
| **Quality** | `openai/gpt-oss-120b` | Best decisions | Strongest reasoning, still cheap |
| **Local** | `ollama llama3.1:8b` | Free baseline | $0, offline, comparison anchor |

*Optional 4th for model-family diversity:* `qwen/qwen3.8-27b`.

---

## 4. Estimated cost for a full run

**Run size:** AI ingestion fires once per *base-supplier × combo × batch-year*. Summed
over your 8 suppliers there are **47 batch-years**. Per Groq model that's 47 runs ×
3 patterns = **141 ingestion runs**, each making 3–4 LLM calls → **~450–500 Groq
requests per model**, at roughly ~1.5K input / ~0.9K output tokens per run.

Approximate token totals per model for the full run: **~2M input, ~1.2M output.**

| Model | Full-run input cost | Full-run output cost | **Total (≈)** |
|---|---:|---:|---:|
| `openai/gpt-oss-20b` | ~$0.15 | ~$0.36 | **~$0.51** |
| `openai/gpt-oss-120b` | ~$0.30 | ~$0.72 | **~$1.02** |
| `qwen/qwen3.8-27b` | ~$1.60 | ~$4.80 | **~$6.40** |
| `ollama llama3.1:8b` | $0 | $0 | **$0** |

**Takeaway:** even running all three Groq models end-to-end costs well under **$10**.
Cost is effectively a non-issue; choose on **quality + speed + model-family diversity**,
which is exactly what the recommended lineup optimizes for.

---

## 5. Notes for wiring this up

- Running **two Groq models** means splitting today's single `groq` agent type into two
  labeled configs (e.g. `groq_gptoss20`, `groq_gptoss120`), each using `GroqClient` with
  its own `GROQ_MODEL`. `COMBOS` / `MODEL_GROUPS` in `scripts/phase2_run.py`, the LLM
  factory, and the cost/label fields need to distinguish them so the dashboard reports
  them separately.
- Keep the **retry/backoff** in `groq_client.py` — harmless on paid tier, protects
  against bursts.
- The aggressive **token-shrinking** (tiny samples, `max_tokens=600`) was added for the
  free tier. On paid tier you can relax these for higher-quality decisions; I'd keep the
  pandas-based schema step (it's a genuine cost/latency win regardless of tier).
