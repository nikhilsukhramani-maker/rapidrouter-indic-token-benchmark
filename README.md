# Indic Token Cost Benchmark (Rapid Router)

Reproducible token-count measurements for the exact same 107-word passage in **English and nine Indian languages** (Hindi, Marathi, Bengali, Tamil, Telugu, Gujarati, Kannada, Malayalam, Punjabi) across 12 frontier and open-weight LLMs.

- **Full write-up & live INR cost impact:** [rapidrouter.ai/research/indic-token-cost](https://rapidrouter.ai/research/indic-token-cost)
- **Live INR model prices:** [rapidrouter.ai/price-index](https://rapidrouter.ai/price-index)
- **Cheapest models for Hindi:** [rapidrouter.ai/best/hindi](https://rapidrouter.ai/best/hindi)

## Why this matters

Per-million-token pricing tables assume English tokenization. In Indian scripts, the same business message can take **1.2x to 11.3x as many tokens** depending on the model's tokenizer—turning a cheaper per-token model into a more expensive bill in production.

## Measured Prompt Tokens (Measured 2026-10-23)

Method: The same passage in English and nine Indian languages (Hindi, Marathi, Bengali, Tamil, Telugu, Gujarati, Kannada, Malayalam, Punjabi), sent to each model through the Rapid Router API; prompt tokens reported by the provider, minus the count for a one-word message.

| Model | EN | HI | MR | BN | TA | TE | GU | KN | ML | PA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `openai/gpt-5-mini` | 121 | 173 (1.4x) | 218 (1.8x) | 183 (1.5x) | 251 (2.1x) | 247 (2.0x) | 214 (1.8x) | 232 (1.9x) | 249 (2.1x) | 351 (2.9x) |
| `openai/gpt-4o-mini` | 121 | 173 (1.4x) | 218 (1.8x) | 183 (1.5x) | 251 (2.1x) | 247 (2.0x) | 214 (1.8x) | 232 (1.9x) | 249 (2.1x) | 351 (2.9x) |
| `anthropic/claude-haiku-4-5` | 127 | 412 (3.2x) | 454 (3.6x) | 469 (3.7x) | 607 (4.8x) | 564 (4.4x) | 524 (4.1x) | 1155 (9.1x) | 806 (6.3x) | 1438 (11.3x) |
| `google/gemini-3.6-flash` | 123 | 153 (1.2x) | 169 (1.4x) | 131 (1.1x) | 176 (1.4x) | 224 (1.8x) | 232 (1.9x) | 232 (1.9x) | 243 (2.0x) | 370 (3.0x) |
| `meta-llama/llama-3.3-70b-instruct` | 123 | 291 (2.4x) | 344 (2.8x) | 686 (5.6x) | 1021 (8.3x) | 1097 (8.9x) | 990 (8.0x) | 1138 (9.3x) | 1227 (10.0x) | 1132 (9.2x) |
| `qwen/qwen3-235b-a22b-instruct-2507` | 123 | 561 (4.6x) | 582 (4.7x) | 605 (4.9x) | 842 (6.8x) | 941 (7.7x) | 891 (7.2x) | 893 (7.3x) | 1018 (8.3x) | 1081 (8.8x) |
| `deepseek/deepseek-v3.2` | 124 | 343 (2.8x) | 363 (2.9x) | 226 (1.8x) | 405 (3.3x) | 488 (3.9x) | 484 (3.9x) | 463 (3.7x) | 577 (4.7x) | 644 (5.2x) |
| `mistralai/ministral-14b-latest` | 124 | 208 (1.7x) | 261 (2.1x) | 229 (1.8x) | 294 (2.4x) | 290 (2.3x) | 359 (2.9x) | 284 (2.3x) | 341 (2.8x) | 410 (3.3x) |
| `z-ai/glm-5.3` | 123 | 534 (4.3x) | 574 (4.7x) | 574 (4.7x) | 1021 (8.3x) | 1097 (8.9x) | 990 (8.0x) | 1138 (9.3x) | 1227 (10.0x) | 1132 (9.2x) |
| `x-ai/grok-4.6` | 121 | 198 (1.6x) | 244 (2.0x) | 260 (2.1x) | 333 (2.8x) | 521 (4.3x) | 473 (3.9x) | 525 (4.3x) | 470 (3.9x) | 842 (7.0x) |
| `moonshotai/kimi-k2-instruct-0905` | 121 | 340 (2.8x) | 355 (2.9x) | 335 (2.8x) | 548 (4.5x) | 513 (4.2x) | 467 (3.9x) | 457 (3.8x) | 425 (3.5x) | 518 (4.3x) |
| `sarvam/sarvam-105b` | 123 | 153 (1.2x) | 169 (1.4x) | 131 (1.1x) | 176 (1.4x) | 167 (1.4x) | 188 (1.5x) | 179 (1.5x) | 208 (1.7x) | 220 (1.8x) |

## Reproduce It Yourself

```bash
export RR_KEY="your_rapidrouter_api_key"
python3 indic-token-study.py
```

Every model in the table is called through one OpenAI-compatible endpoint (`https://rapidrouter.ai/api/v1`) from [Rapid Router](https://rapidrouter.ai) (free daily tier available; INR/UPI billing with GST invoices or USD billing).

## Files

- `indic-token-study.json` — full passages, word counts, and measured token counts
- `indic-token-study.csv` — flat CSV with token counts and `vs_en` multipliers
- `indic-token-texts.json` — parallel 10-language prompt corpus
- `indic-token-study.py` — reproducible benchmark runner

## License

MIT — cite `https://rapidrouter.ai/research/indic-token-cost` if you use this dataset in articles, papers, or benchmarks.
