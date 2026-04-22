# Free AI Text Processing API

A production-ready REST API for text processing powered by Groq (Llama 3.3 70B).

**Live endpoint:** https://theoxicew-obedience-text-api.hf.space

## Features

- **No authentication required** — just POST your text
- **5 endpoints** covering the most common NLP tasks
- **Low latency** — powered by Groq's ultra-fast inference

## Endpoints

| Endpoint | Description | Example output |
|---|---|---|
| POST /summarize | Summarize long text | TL;DR in 2-3 sentences |
| POST /sentiment | Analyze sentiment | positive / negative / neutral + score |
| POST /keywords | Extract keywords | Top 5-10 keywords |
| POST /translate | Translate text | Translated to target language |
| POST /clean | Clean & normalize text | Remove noise, fix formatting |

## Quick Start

{"detail":[{"type":"json_invalid","loc":["body",0],"msg":"JSON decode error","input":{},"ctx":{"error":"Expecting value"}}]}{"detail":[{"type":"json_invalid","loc":["body",0],"msg":"JSON decode error","input":{},"ctx":{"error":"Expecting value"}}]}

## Response Format



## Use Cases

- Automate content moderation
- Build research tools
- Power chatbots with context extraction
- Translate multilingual customer feedback
- Build SEO tools that extract keywords at scale

## Pricing

Currently **free** during beta. 

Want higher rate limits or SLA? Contact: vobedience65@gmail.com

## Tech Stack

- **FastAPI** — async Python web framework
- **Groq** — ultra-fast LLM inference (llama-3.3-70b-versatile)
- **HuggingFace Spaces** — hosting

---

Star ⭐ this repo if you find it useful!
