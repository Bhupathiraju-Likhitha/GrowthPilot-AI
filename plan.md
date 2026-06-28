# GrowthPilot AI - Project Plan

## Objective

Build a full-stack web application called **GrowthPilot AI**, an AI Business Advisor that uses **Ollama (Llama 3)** for business recommendations and **Hindsight Cloud** for persistent memory.

The application should remember business information, previous conversations, recommendations, and user feedback so future responses become personalized.

---

# Tech Stack

Frontend

* React
* Vite
* TypeScript
* Tailwind CSS
* shadcn/ui
* React Router
* Axios

Backend

* FastAPI
* Python
* Pydantic
* Uvicorn

LLM

* Ollama
* Llama 3

Memory

* Hindsight Cloud

---

# Folder Structure

frontend/
backend/

---

# Pages

## Business Setup

Collect:

* Business Name
* Industry
* Business Stage
* Monthly Revenue
* Marketing Budget
* Business Goal
* Competitor (optional)

Save using:

POST /business

---

## Dashboard

Display

* Business Name
* Business Goal
* Revenue
* Budget
* Memory Count
* Last Recommendation

Buttons

* Ask AI
* Memory Timeline

---

## AI Chat

Chat interface similar to ChatGPT.

User asks business questions.

Flow

Question

↓

Retrieve memories from Hindsight

↓

Build prompt

↓

Send prompt to Ollama

↓

Receive answer

↓

Save conversation to Hindsight

↓

Return structured response

---

## Memory Timeline

Display stored memories in chronological order.

Each item contains

* Title
* Description
* Timestamp

---

# Backend APIs

POST /business

Store business profile in Hindsight.

---

GET /dashboard

Return dashboard information.

---

POST /chat

Input

question

Steps

1. Retrieve business profile.
2. Retrieve relevant memories from Hindsight.
3. Build prompt.
4. Send prompt to Ollama.
5. Receive response.
6. Save conversation to Hindsight.
7. Return structured response.

Response

* Analysis
* Recommendations
* Expected Impact
* Next Action

---

GET /timeline

Return stored memories.

---

# Prompt Template

Business Profile

Relevant Memories

Current Question

Generate

* Business Analysis
* Recommendations
* Expected Impact
* Next Action

---

# Hindsight

Store

* Business Profile
* Conversations
* Recommendations
* Feedback

Retrieve relevant memories before every AI request.

---

# Ollama

Use local Ollama.

Model

llama3

Only one model call per user request.

---

# Frontend Flow

Business Setup

↓

Dashboard

↓

AI Chat

↓

Timeline

---

# Backend Flow

Receive Request

↓

Retrieve Memory

↓

Build Prompt

↓

Call Ollama

↓

Store Memory

↓

Return Response

---

# UI

Modern SaaS design.

Responsive.

Light and dark themes.

Professional business dashboard.

Smooth animations.

---

# Important

* Keep the architecture modular.
* Separate frontend and backend.
* Use reusable components.
* Use REST APIs.
* Do not implement authentication.
* Do not implement payment.
* Keep the project simple and production-ready.
* Focus on demonstrating persistent memory using Hindsight and business reasoning using Ollama.
