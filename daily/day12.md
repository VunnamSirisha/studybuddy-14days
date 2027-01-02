# Day 12 – Introduction to n8n

## What is n8n?
n8n is a visual workflow automation platform that connects different applications and AI models using nodes.

## Triggers
Triggers start a workflow. Examples include Manual Trigger, Schedule Trigger, Webhook and Chat Trigger.

## Nodes
Nodes are individual steps in a workflow. Each node performs a specific task.

## JSON Data
n8n transfers data between nodes using JSON items.

## Expressions
Expressions help retrieve data from previous nodes.

Example:
`{{ $json.title }}`

## My Workflow
Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain.

## Output
The workflow fetches information from Wikipedia and uses an AI model to generate three simple StudyBuddy bullet points.

## What I Learned
I learned how to create workflows, connect nodes, use JSON data, write expressions and connect AI models in n8n.