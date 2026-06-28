from fastapi import FastAPI, HTTPException, Query
from dotenv import load_dotenv
import os
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from datetime import datetime

from .models import BusinessProfile, ChatRequest, ChatResponse, DashboardResponse, MemoryItem
from .clients.hindsight import HindsightClient
from .clients.ollama import OllamaClient

# Load environment variables from .env if present
load_dotenv()

app = FastAPI(title="GrowthPilot AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

hindsight = HindsightClient()
ollama = OllamaClient()


@app.post("/business", response_model=BusinessProfile)
async def create_business(profile: BusinessProfile):
    saved = await hindsight.save_business_profile(profile)
    return saved


@app.get("/businesses", response_model=List[BusinessProfile])
async def list_businesses():
    return await hindsight.list_business_profiles()


@app.get("/business/{business_id}", response_model=BusinessProfile)
async def get_business(business_id: str):
    business = await hindsight.get_business_profile(business_id)
    if not business:
        raise HTTPException(status_code=404, detail="Business profile not found.")
    return business


@app.get("/dashboard", response_model=DashboardResponse)
async def get_dashboard(business_id: Optional[str] = Query(None)):
    business = await hindsight.get_business_profile(business_id)
    if not business:
        raise HTTPException(status_code=404, detail="Business profile not found. Create one on /business.")

    memories = await hindsight.get_memories(business.business_id)
    last_reco = None
    for m in reversed(memories):
        if "recommend" in m.title.lower() or "recommend" in m.description.lower():
            last_reco = m.description
            break

    return DashboardResponse(
        business_name=business.name,
        goal=business.goal,
        monthly_revenue=business.monthly_revenue,
        marketing_budget=business.marketing_budget,
        memory_count=len(memories),
        last_recommendation=last_reco,
    )


@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    business = await hindsight.get_business_profile(req.business_id)
    if not business:
        raise HTTPException(status_code=400, detail="Business profile not found. Set a valid business_id or create a business first.")

    relevant = await hindsight.search_memories(req.question, business.business_id, limit=5)
    relevant_text = [m.description for m in relevant]
    prompt_context = await hindsight.build_context(business, relevant_text)
    prompt = (
        f"{prompt_context}\n\n"
        f"User Question:\n{req.question}\n\n"
        "Generate:\n- Business Analysis\n- Recommendations\n- Expected Impact\n- Next Action\n"
    )

    llm_text = await ollama.generate(prompt)

    title = f"Chat: {req.question[:60]}"
    await hindsight.save_memory(title=title, description=llm_text, business_id=business.business_id, tags=["chat"])

    summary = await hindsight.reflect(
        query=f"Summarize the guidance for this business question: {req.question}",
        context=prompt_context,
        business_id=business.business_id,
    )
    if summary:
        await hindsight.save_memory(title=f"Summary: {req.question[:60]}", description=summary, business_id=business.business_id, tags=["summary"])

    parsed = {"analysis": [], "recommendations": [], "expected_impact": [], "next_action": []}
    current_section = None
    section_map = {
        "business analysis": "analysis",
        "analysis": "analysis",
        "recommendations": "recommendations",
        "expected impact": "expected_impact",
        "impact": "expected_impact",
        "next action": "next_action",
        "action": "next_action",
    }

    for raw_line in llm_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        normalized = line.lower().rstrip(":")
        if normalized in section_map:
            current_section = section_map[normalized]
            continue

        if current_section:
            parsed[current_section].append(line)
        else:
            parsed["recommendations"].append(line)

    analysis = "\n".join(parsed["analysis"]).strip()
    recommendations = "\n".join(parsed["recommendations"]).strip()
    expected_impact = "\n".join(parsed["expected_impact"]).strip() or None
    next_action = "\n".join(parsed["next_action"]).strip() or None

    if not recommendations:
        recommendations = llm_text

    return ChatResponse(
        analysis=analysis,
        recommendations=recommendations,
        expected_impact=expected_impact,
        next_action=next_action,
    )


@app.get("/timeline", response_model=List[MemoryItem])
async def timeline(business_id: Optional[str] = Query(None)):
    if not business_id:
        business = await hindsight.get_business_profile()
        if not business:
            raise HTTPException(status_code=404, detail="Business profile not found. Create one on /business.")
        business_id = business.business_id

    memories = await hindsight.get_memories(business_id)
    for m in memories:
        if isinstance(m.timestamp, str):
            try:
                m.timestamp = datetime.fromisoformat(m.timestamp)
            except Exception:
                pass
    return memories
