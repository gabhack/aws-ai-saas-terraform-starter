import os
from typing import List, Optional, Dict, Any

try:
    import boto3
    from botocore.exceptions import ClientError
except ImportError:
    boto3 = None
    ClientError = Exception

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="AWS AI SaaS Starter — Bedrock Converse + Prompt Caching + Guardrails",
    version="1.0.0",
)

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
DEFAULT_MODEL = os.getenv("BEDROCK_MODEL_ID", "anthropic.claude-3-5-sonnet-20241022-v2:0")
GUARDRAIL_ID = os.getenv("BEDROCK_GUARDRAIL_ID")
GUARDRAIL_VERSION = os.getenv("BEDROCK_GUARDRAIL_VERSION", "DRAFT")


class ChatMessage(BaseModel):
    role: str = Field(..., pattern="^(user|assistant)$")
    content: str = Field(..., min_length=1, max_length=16000)


class ChatRequest(BaseModel):
    system_prompt: str = Field(..., min_length=1)
    messages: List[ChatMessage]
    model_id: str = DEFAULT_MODEL
    enable_prompt_caching: bool = True


def build_converse_payload(req: ChatRequest) -> Dict[str, Any]:
    system_blocks: List[Dict[str, Any]] = [{"text": req.system_prompt}]
    if req.enable_prompt_caching:
        system_blocks.append({"cachePoint": {"type": "default"}})

    payload: Dict[str, Any] = {
        "modelId": req.model_id,
        "system": system_blocks,
        "messages": [
            {"role": m.role, "content": [{"text": m.content}]} for m in req.messages
        ],
        "inferenceConfig": {"maxTokens": 1024, "temperature": 0.2},
    }
    if GUARDRAIL_ID:
        payload["guardrailConfig"] = {
            "guardrailIdentifier": GUARDRAIL_ID,
            "guardrailVersion": GUARDRAIL_VERSION,
        }
    return payload


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "region": AWS_REGION, "arch": "arm64-graviton-ready"}


@app.post("/v1/chat")
def chat(req: ChatRequest) -> Dict[str, Any]:
    if boto3 is None:
        raise HTTPException(status_code=500, detail="boto3 is not installed")
    client = boto3.client("bedrock-runtime", region_name=AWS_REGION)
    payload = build_converse_payload(req)
    try:
        resp = client.converse(**payload)
        blocks = resp.get("output", {}).get("message", {}).get("content", [])
        text = "".join(b.get("text", "") for b in blocks if "text" in b)
        return {
            "text": text,
            "stop_reason": resp.get("stopReason"),
            "usage": resp.get("usage", {}),
        }
    except ClientError as exc:
        raise HTTPException(status_code=502, detail=str(exc))
