# AWS AI SaaS Terraform Starter (Graviton + Bedrock Converse + OIDC + `AGENTS.md`)

Production-ready, FinOps-optimized AWS AI SaaS starter kit built for **zero long-lived credentials**, **20% cheaper ARM64 Graviton compute**, **50% cheaper CloudWatch Infrequent Access logs**, and **90% cheaper Amazon Bedrock Prompt Caching**.

## What Is Included (Open-Core · MIT)
- **`app/main.py` & `Dockerfile` (`linux/arm64`)**: FastAPI service using the unified **Amazon Bedrock Converse API** with explicit `cachePoint` Prompt Caching and inline **Bedrock Guardrails**.
- **`terraform/`**: ECS Fargate ARM64 Graviton task definition, immutable ECR repo with scan-on-push, least-privilege Bedrock IAM task role, CloudWatch Logs `INFREQUENT_ACCESS` (14-day retention), and GitHub Actions OIDC trust policy.
- **`ci/github-actions-deploy.yml (copy to .github/workflows/deploy.yml)`**: Zero-secret OIDC deployment pipeline building native `linux/arm64` containers via Docker Buildx.
- **`AGENTS.md` + `llms.txt`**: Ready-to-use AI coding agent instructions for **Cursor**, **Claude Code**, and **Codex**.

## Quickstart (Local Verification)
```bash
git clone https://github.com/gabhack/aws-ai-saas-terraform-starter.git
cd aws-ai-saas-terraform-starter
python3 -m unittest app/test_payload.py
```

> **Zero-Install FinOps Guardrail (`uvx` MCP) & 30-Second Waste Diagnostic:**
> - **Scan Terraform & LLM costs directly inside Claude Code / Cursor (zero AWS keys):** `uvx --from git+https://github.com/gabhack/aws-finops-guard aws-finops-guard-mcp` ([gabhack/aws-finops-guard](https://github.com/gabhack/aws-finops-guard))
> - **Production `CLAUDE.md` + `.mcp.json` + 5 FinOps Terraform Modules Kit (`$3.99` One-Time):** [Instant Download →](https://gabbler407.gumroad.com/l/claude-mcp-finops-kit?utm_source=github&utm_medium=readme&utm_campaign=aws-ai-saas-starter)
> - **Free 30-Second AWS & LLM Waste Self-Diagnostic + 48h Read-Only Audit (`$99`):** [Run Self-Diagnostic →](https://gabrielnino.com/finops-audit/#self-diagnostic)

## Estimate Your AWS & Bedrock Bill Before Deploying
Use our 100 free client-side AWS calculators & free 2027 FinOps PDF playbook (zero signup):
- **[Free 2027 PDF Playbook: 48 Multi-Cloud Exam Hacks + 7 AWS/LLM FinOps Cost Fixes](https://gabrielnino.com/free-kit/)**
- **[AWS Bedrock & LLM Token Cost Calculator](https://gabrielnino.com/aws-cloud-tools/tools/aws-bedrock-llm-cost-calculator/)**
- **[RunPod vs Modal vs Lambda Labs vs AWS H100/B200 GPU Calculator](https://gabrielnino.com/aws-cloud-tools/tools/runpod-vs-modal-vs-lambda-labs-vs-aws-sagemaker-gpu-calculator/)**
- **[Render vs Railway vs Fly.io vs AWS ECS Fargate TCO Calculator](https://gabrielnino.com/aws-cloud-tools/tools/render-vs-railway-vs-fly-io-vs-aws-ecs-fargate-calculator/)**
- **[AWS IAM Least-Privilege Policy Auditor](https://gabrielnino.com/aws-cloud-tools/tools/aws-iam-policy-auditor/)**
- **[Terraform AWS FinOps Waste Linter](https://gabrielnino.com/aws-cloud-tools/tools/terraform-aws-finops-linter/)**
- **[FinOps Certified Practitioner (FOCP) + FOCUS 1.2 Guide (2027)](https://gabrielnino.com/cloudcert-lab/exams/finops-certified-practitioner-focus-1-2-guide-2027/)**

## Open-Core vs. Impulse Pro Kits (`$2.99`–`$7`) & 48h Async Audit (`$99`)
| Capability | This Starter (Free MIT) | [Pro Kits (`$2.99`–`$7`) & `$99` Audit](https://gabbler407.gumroad.com/?utm_source=github&utm_medium=readme&utm_campaign=aws-ai-saas-starter) |
| :--- | :---: | :---: |
| FastAPI + Bedrock Converse + Prompt Caching + Guardrails | ✅ | ✅ |
| Terraform ECS Fargate ARM64 + OIDC + Infrequent Access Logs | ✅ | ✅ |
| `AGENTS.md` for Cursor / Claude Code | ✅ | ✅ |
| Production `CLAUDE.md` + `.mcp.json` + 5 FinOps Terraform Modules (`$3.99` One-Time — [Checkout →](https://gabbler407.gumroad.com/l/claude-mcp-finops-kit)) | — | ✅ |
| Automated AWS & LLM FinOps Guard Pro (`$7` One-Time — [Checkout →](https://gabbler407.gumroad.com/l/aws-finops-guard-pro)) | — | ✅ |
| Senior System Design & Code Playbook / Pro Bundle (`$4.99` — [Checkout →](https://gabbler407.gumroad.com/l/vwfhp)) | — | ✅ |
| CloudCert Lab Pro Vault — 4,220 Exam Scenarios (`$3.99` — [Checkout →](https://gabbler407.gumroad.com/l/cloudcert-lab-pro)) | — | ✅ |
| 48h Async AWS & LLM FinOps Audit (`$99` — [Self-Diagnostic](https://gabrielnino.com/finops-audit/#self-diagnostic) · [Checkout →](https://gabbler407.gumroad.com/l/aws-finops-audit-99)) | — | ✅ |
| 7-Day Turnkey B2B AI Employee Deployment ([turingagentes.com](https://turingagentes.com/?utm_source=github&utm_medium=readme&utm_campaign=aws-ai-saas-starter)) | — | ✅ |

## Companion Engineering Handbook (Paperback `$14.99` / Kindle `$4.99` / KU `$0`)
- **[Building Production MCP Servers & Self-Hosted AI Agents: A Hands-On Engineering Handbook with Python and n8n (2026–2027 Edition)](https://www.amazon.com/dp/B0HVHRX4YP)** ([Kindle Edition](https://www.amazon.com/dp/B0HTKF39YF)) — Deep dive into production MCP servers, self-hosted agent stacks, and cloud blueprints.

---

## Gabriel Niño · Cloud & AI Ecosystem
- **Main Hub (42 KDP Books, Blog & Open-Source Tools):** [gabrielnino.com](https://gabrielnino.com/)
- **48h Async AWS & LLM FinOps Audit (`$99`):** [gabrielnino.com/finops-audit](https://gabrielnino.com/finops-audit/)
- **Live AI & MCP Engineering Workshops:** [gabrielnino.com/taller-ia](https://gabrielnino.com/taller-ia/)
- **Custom MCP & Cloud Architecture Sprints:** [gabrielnino.com/sprints](https://gabrielnino.com/sprints/)
