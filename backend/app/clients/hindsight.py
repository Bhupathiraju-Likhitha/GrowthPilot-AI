import asyncio
import os
import uuid
from datetime import datetime
from typing import Dict, List, Optional

from hindsight_client.hindsight_client import Hindsight

from ..models import BusinessProfile, MemoryItem


class HindsightClient:
    """Official Hindsight SDK-backed memory client."""

    def __init__(self):
        self.api_key = os.getenv("HINDSIGHT_API_KEY")
        self.base_url = os.getenv("HINDSIGHT_BASE_URL", "https://api.hindsight.vectorize.io")
        self.bank_id = os.getenv("HINDSIGHT_BANK_ID")
        self.client = None
        self._business_profiles: Dict[str, BusinessProfile] = {}
        self._active_business_id: Optional[str] = None
        self._memories: Dict[str, List[MemoryItem]] = {}

        if self.api_key and self.base_url and self.bank_id:
            self.client = Hindsight(base_url=self.base_url, api_key=self.api_key)

    def _ensure_client(self) -> Optional[Hindsight]:
        return self.client

    async def _call_with_timeout(self, coro, timeout_sec: float = 5):
        """Wrap SDK calls with a timeout to prevent hanging."""
        try:
            return await asyncio.wait_for(coro, timeout=timeout_sec)
        except asyncio.TimeoutError:
            print(f"Hindsight SDK call timed out after {timeout_sec}s")
            return None
        except Exception as exc:
            print(f"Hindsight SDK call failed: {exc}")
            return None

    def _build_memory_item(self, index: int, content: str, title: Optional[str] = None, timestamp: Optional[datetime] = None, tags: Optional[List[str]] = None) -> MemoryItem:
        return MemoryItem(
            id=f"hindsight-{index}-{uuid.uuid4().hex[:8]}",
            title=title or "Hindsight memory",
            description=content,
            timestamp=timestamp or datetime.utcnow(),
            tags=tags or ["hindsight"],
        )

    async def save_business_profile(self, profile: BusinessProfile) -> BusinessProfile:
        self._business_profiles[profile.business_id] = profile
        self._active_business_id = profile.business_id
        client = self._ensure_client()
        if client:
            await self._call_with_timeout(
                client.aretain(
                    bank_id=self.bank_id,
                    content=f"Business profile: {profile.model_dump_json()}",
                    context="Business profile update",
                    tags=["business", "profile", f"business:{profile.business_id}"],
                    metadata={"type": "business_profile", "business_id": profile.business_id},
                )
            )
        return profile

    async def list_business_profiles(self) -> List[BusinessProfile]:
        return list(self._business_profiles.values())

    async def get_business_profile(self, business_id: Optional[str] = None) -> Optional[BusinessProfile]:
        if business_id:
            return self._business_profiles.get(business_id)
        if self._active_business_id:
            return self._business_profiles.get(self._active_business_id)
        return next(iter(self._business_profiles.values()), None)

    async def set_active_business(self, business_id: str) -> None:
        if business_id in self._business_profiles:
            self._active_business_id = business_id

    async def save_memory(self, title: str, description: str, business_id: str, tags: Optional[List[str]] = None):
        tags = tags or []
        item_id = f"mem-{business_id}-{datetime.utcnow().timestamp()}"
        item = {
            "id": item_id,
            "title": title,
            "description": description,
            "timestamp": datetime.utcnow().isoformat(),
            "tags": tags,
        }
        client = self._ensure_client()
        if client:
            await self._call_with_timeout(
                client.aretain(
                    bank_id=self.bank_id,
                    content=f"{title}\n\n{description}",
                    context=title,
                    tags=tags + ["memory", f"business:{business_id}"],
                    metadata={"type": "conversation", "business_id": business_id},
                )
            )

        self._memories.setdefault(business_id, []).append(
            MemoryItem(
                id=item["id"],
                title=item["title"],
                description=item["description"],
                timestamp=datetime.fromisoformat(item["timestamp"]),
                tags=item["tags"],
            )
        )
        return item

    async def get_memories(self, business_id: Optional[str] = None) -> List[MemoryItem]:
        business_id = business_id or self._active_business_id
        if not business_id:
            return []

        local_memories = list(self._memories.get(business_id, []))
        client = self._ensure_client()
        if not client:
            return local_memories

        try:
            response = await client._memory_api.list_memories(
                bank_id=self.bank_id,
                limit=200,
                _request_timeout=300,
            )
        except Exception:
            return local_memories

        items: List[MemoryItem] = []
        candidates = []
        for attr in ("memory_units", "items", "results", "data"):
            value = getattr(response, attr, None)
            if value is not None:
                candidates.append(value)
        if isinstance(response, list):
            candidates.append(response)

        for group in candidates:
            if isinstance(group, list):
                for index, entry in enumerate(group):
                    content = None
                    title = None
                    tags = []
                    metadata = {}
                    timestamp = None
                    if hasattr(entry, "content"):
                        content = entry.content
                    elif hasattr(entry, "text"):
                        content = entry.text
                    elif isinstance(entry, dict):
                        content = entry.get("content") or entry.get("text") or entry.get("description")
                        title = entry.get("title") or entry.get("context")
                        tags = entry.get("tags") or []
                        metadata = entry.get("metadata") or {}
                        timestamp = entry.get("timestamp")
                    if not content:
                        continue
                    if f"business:{business_id}" not in tags and metadata.get("business_id") != business_id:
                        continue
                    if timestamp:
                        try:
                            timestamp = datetime.fromisoformat(timestamp)
                        except Exception:
                            timestamp = datetime.utcnow()
                    else:
                        timestamp = datetime.utcnow()
                    items.append(self._build_memory_item(index, str(content), title=title, timestamp=timestamp, tags=tags or ["hindsight"]))
            elif isinstance(group, dict):
                for index, entry in enumerate(group.values()):
                    if isinstance(entry, dict):
                        content = entry.get("content") or entry.get("text") or entry.get("description")
                        title = entry.get("title") or entry.get("context")
                        tags = entry.get("tags") or []
                        metadata = entry.get("metadata") or {}
                        timestamp = entry.get("timestamp")
                        if not content:
                            continue
                        if f"business:{business_id}" not in tags and metadata.get("business_id") != business_id:
                            continue
                        if timestamp:
                            try:
                                timestamp = datetime.fromisoformat(timestamp)
                            except Exception:
                                timestamp = datetime.utcnow()
                        else:
                            timestamp = datetime.utcnow()
                        items.append(self._build_memory_item(index, str(content), title=title, timestamp=timestamp, tags=tags or ["hindsight"]))
        items.extend(local_memories)
        items.sort(key=lambda item: item.timestamp, reverse=True)
        return items

    async def search_memories(self, query: str, business_id: Optional[str] = None, limit: int = 10) -> List[MemoryItem]:
        business_id = business_id or self._active_business_id
        client = self._ensure_client()
        if not client or not business_id:
            q = query.lower()
            hits = [m for m in self._memories.get(business_id or "", []) if q in m.title.lower() or q in m.description.lower()]
            return hits[:limit]

        recalled = await self.recall_memories(query, business_id, limit=limit)
        return [self._build_memory_item(index, item) for index, item in enumerate(recalled)]

    async def recall_memories(self, query: str, business_id: str, limit: int = 5) -> List[str]:
        client = self._ensure_client()
        if not client or not business_id:
            return []

        response = await self._call_with_timeout(
            client.arecall(
                bank_id=self.bank_id,
                query=query,
                max_tokens=2048,
                budget="mid",
                tags=[f"business:{business_id}"],
                tags_match="all",
            ),
            timeout_sec=8
        )
        if not response:
            q = query.lower()
            hits = [m.description for m in self._memories.get(business_id, []) if q in m.title.lower() or q in m.description.lower()]
            return hits[:limit]

        results: List[str] = []
        if getattr(response, "answer", None):
            results.append(response.answer)
        for attr in ("results", "items", "memory_units"):
            group = getattr(response, attr, None)
            if isinstance(group, list):
                for item in group[:limit]:
                    content = getattr(item, "content", None) or getattr(item, "text", None)
                    if content:
                        results.append(str(content))
                        if len(results) >= limit:
                            return results[:limit]
        return results[:limit]

    async def build_context(self, business: BusinessProfile, relevant_memories: List[str]) -> str:
        sections = [
            f"Business Profile:\nName: {business.name}\nIndustry: {business.industry or 'N/A'}\nGoal: {business.goal or 'N/A'}"
        ]
        if relevant_memories:
            sections.append("Relevant Memories:\n" + "\n".join(f"- {m}" for m in relevant_memories))
        return "\n\n".join(sections)

    async def reflect(self, query: str, context: str, business_id: Optional[str] = None) -> Optional[str]:
        client = self._ensure_client()
        if not client:
            return None
        tags = [f"business:{business_id}"] if business_id else None
        response = await self._call_with_timeout(
            client.areflect(
                bank_id=self.bank_id,
                query=query,
                context=context,
                budget="mid",
                max_tokens=512,
                tags=tags,
                tags_match="all" if tags else "any",
            ),
            timeout_sec=8
        )
        return getattr(response, "answer", None) or None if response else None
