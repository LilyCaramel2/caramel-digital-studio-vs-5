# Local model shortlist and token-conservation test phase

**Date:** 2026-11-25
**Repository:** `LilyCaramel2/caramel-digital-studio-vs-5`
**Status:** research and planning only. No model runtime is configured in this repository.

## Recommended small local models

| Model family | First model to test | Approximate size | Strengths | Licence and care point |
|---|---|---:|---|---|
| **Gemma 4** | `gemma4:e2b` | 2.3B effective, about 4.6-7.5 GB in Ollama | Google-adjacent document work, multimodal input, reasoning, coding, tool-oriented workflows, 128K context | Google Gemma terms apply. Review the current terms before redistribution or commercial embedding. |
| **Gemma 4** | `gemma4:e4b` | 4.5B effective, about 6.6-9.5 GB | Stronger general local assistant, image input, reasoning, coding, 128K context | Same Gemma terms review. Good second test when the machine has more memory. |
| **Qwen3** | `Qwen3-4B` | 4B | Coding, structured output, reasoning mode, tool use, and 100+ languages | Apache-2.0 model card. Check the current card and tokenizer guidance before deployment. |
| **Phi-4** | `Phi-4-mini-instruct` | 3.8B | Compact reasoning, multilingual text, mathematics, function calling, 128K context | MIT model card. Microsoft documents known accuracy and language coverage limits, so test South African language tasks separately. |
| **Ministral 3** | `Ministral-3-3B-Instruct-2512` | 3.4B language model | Efficient multilingual assistant with vision and 256K context | Apache-2.0 model card. Confirm the exact runtime support and quantised file before selection. |
| **Granite** | `granite-3.3-2b-instruct` | 2B | Long-document work, structured reasoning, coding, instruction following, 128K context | Apache-2.0 model card. Language coverage is useful for major European and Asian languages; African-language quality needs a separate test. |
| **SmolLM2** | `SmolLM2-1.7B-Instruct` | 1.7B | Very light on-device baseline, quick classification, short rewriting, simple extraction | Apache-2.0 model card. Use as a speed and privacy baseline rather than the main coding model. |
| **Llama 3.2** | `Llama-3.2-3B-Instruct` | 3B | Broad local ecosystem and general instruction following | Meta Llama licence applies. Accept the licence and review its use restrictions before deployment. |

The shortlist deliberately includes more than Gemma, Qwen, GLM, and Phi. GLM remains a strong later experiment for agentic coding and tool use, while the first baseline should stay small and easy to reproduce. OpenManus is an orchestration layer rather than a model family, so test it after a dependable local model route exists.

## Suggested first two tests

1. **Gemma 4 E2B** for the Google-adjacent, multimodal, low-cost route.
2. **Qwen3 4B** for repository work, coding, structured output, and multilingual instruction following.

Add Phi-4-mini as the compact reasoning comparison. Add Granite 2B or SmolLM2 1.7B when a lower-memory baseline is useful. Test Ministral 3 when vision and multilingual work justify a broader runtime check.

## Token-conservation test phase

Run this in a separate approved local environment. Keep the static website and repository secrets unchanged.

### Batch A: runtime baseline

- Record machine operating system, CPU, RAM, GPU or integrated graphics, storage, and available disk space.
- Select one runtime, such as Ollama, LM Studio, llama.cpp, or MLX for Apple Silicon.
- Download one quantised Gemma model and one quantised Qwen model.
- Record download size, loaded memory, first-token latency, tokens per second, and idle memory.
- Run the same short prompt set against both models.

### Batch B: Caramel task set

Use synthetic or public-safe inputs only. Include:

- a 300-word source-grounded blog brief;
- a concise Markdown handover;
- a small HTML and JavaScript debugging task;
- structured JSON extraction;
- an accessibility review of a static page;
- a short image description if the selected model supports vision;
- a translation sample in English, Afrikaans, isiXhosa, or isiZulu, labelled as an experiment.

Score each response for factual grounding, instruction following, code correctness, output format, language quality, latency, and memory use. Keep the source text local.

### Batch C: privacy and repeatability

- Confirm the runtime operates with network access disabled after model download.
- Confirm prompts and outputs remain in the approved local folder.
- Record model file checksums and runtime version.
- Save a compact JSON result and Markdown handover.
- Repeat one task after a clean runtime restart.
- Mark each route as `documented`, `configured`, `tested`, or `ready` only when the corresponding evidence exists.

## Sources

- Gemma 4 local catalogue and sizes: https://ollama.com/library/gemma4
- Qwen3-4B model card: https://huggingface.co/Qwen/Qwen3-4B
- Phi-4-mini model card: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Microsoft Phi-4 overview: https://techcommunity.microsoft.com/blog/educatordeveloperblog/welcome-to-the-new-phi-4-models---microsoft-phi-4-mini--phi-4-multimodal/4386037
- SmolLM2 model card: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Granite 3.3 2B model card: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
- Ministral 3 3B model card: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Llama 3.2 3B model card: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
