# ergo-ai-amazon-free

Open-weights launcher, **vLLM / SGLang** serving profiles, and **Amazon Bedrock** client helpers for **Amazon Ergo (Ergo-1.0)**—Amazon Frontier Model Research's 1.1T-parameter (55B active) Mixture-of-Experts model built for long-horizon software engineering and agentic workflows.

<p align="center">
  
  <img width="480" height="360" alt="image" src="https://github.com/user-attachments/assets/56b58ed2-0340-4c3a-9d21-de79d05deb7e" />

<img width="1436" height="772" alt="images1" src="https://github.com/user-attachments/assets/1cfbfb68-745d-4aea-a6a3-e3f0a95459ae" />
<img width="1200" height="600" alt="images2" src="https://github.com/user-attachments/assets/e0f95d3e-c1d7-4005-95a8-39245c0790eb" />


## Model Specs & Open-Weights Checkpoints

| Checkpoint | Precision | Approx. Footprint | Context / Max Output |
| --- | --- | --- | --- |
| `Amazon-FMR/Ergo` | MXFP4 | ~626 GB | 1M tokens / 128K output |
| `Amazon-FMR/Ergo-mxfp8` | MXFP8 | ~1.17 TB | 1M tokens / 128K output |
| `Amazon-FMR/Ergo-bf16` | BF16 | ~2.22 TB | 1M tokens / 128K output |

- **Benchmark Highlights:** `74.2%` DeepSWE, `65.4%` FMR-Bench AI SWE, `46.2%` Terminal-Bench 4.0, `31.5%` FrontierSWE v2.
- **Managed Speed:** `400+` output tokens/sec on AWS Trainium via Amazon Bedrock (Zero Data Retention).

<p align="center">
<img width="1320" height="743" alt="images3" src="https://github.com/user-attachments/assets/7b8019fb-7715-422e-b972-fbea9a005364" />


## Serving & Bedrock Quickstart

```bash
python -m ergo_client.vllm_launch --checkpoint Amazon-FMR/Ergo --tp 8
python -m ergo_client.bedrock --model amazon.ergo-1-0 --prompt "Audit lock ordering in queue.rs"
```  
<img width="1320" height="743" alt="images4" src="https://github.com/user-attachments/assets/f83990b6-d8fa-484a-a4bd-d0eb5aeff060" />

