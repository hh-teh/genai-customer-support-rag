# GenAI Customer Support System

A production-style GenAI customer support chatbot built with Python, FastAPI, Streamlit, ChromaDB, Hugging Face datasets, SentenceTransformers, and Groq LLM.

## Project Overview

This project uses Retrieval-Augmented Generation (RAG) to answer customer support questions.

The system retrieves relevant support knowledge from a vector database and uses an LLM to generate a clean customer-facing response.

## Features

- FastAPI backend
- Streamlit frontend
- Hugging Face customer support dataset
- ChromaDB vector database
- SentenceTransformers embeddings
- Groq LLM integration
- RAG pipeline
- Retrieved source display

## System Architecture

```text
User
↓
Streamlit Frontend
↓
FastAPI Backend
↓
RAG Retrieval Service
↓
ChromaDB Vector Database
↓
Groq LLM
↓
Generated Answer


