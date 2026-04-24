# AI Engineering Assignment – Cognitive Routing & RAG

## Overview

This project implements a multi-stage AI system for autonomous bot routing, content generation, and threaded argument defense.

## Stack

- Python
- LangGraph
- LangChain
- ChromaDB
- Sentence Transformers
- Groq Llama Models

## Phase 1: Vector Persona Routing

Used embeddings + ChromaDB similarity search to route posts to relevant bot personas.

## Phase 2: Autonomous Content Engine

LangGraph workflow:

Decide Search → Web Search → Draft Post

Returns structured JSON output.

## Phase 3: Combat Engine

Thread-aware RAG reply generation using prior conversation context.

Includes prompt injection defense:
- system role priority
- persona lock
- ignore malicious override attempts

## How to Run

pip install -r requirements.txt
python app.py