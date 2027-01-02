# Day 12 - Introduction to n8n

## What is n8n?
n8n is a workflow automation platform that connects different applications and services using nodes.

## 1. Triggers
Triggers start a workflow. Manual Trigger starts the workflow when we execute it manually.

## 2. Nodes
Nodes perform individual tasks in a workflow. Examples include HTTP Request, Edit Fields and Basic LLM Chain.

## 3. JSON Items
Nodes exchange data in JSON format. Each item contains information such as title and extract.

## 4. Expressions
Expressions dynamically access and use data from previous nodes. Examples:
- {{ $json.title }}
- {{ $json.extract }}

## 5. My Workflow
Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

The workflow fetches Wikipedia content about Artificial Intelligence and uses Groq to generate three simple study points.

## Learning Outcome
I learned how to create a visual AI workflow using n8n and connect it with an LLM.
