# AI Agent Development with Python

An educational project developed to explore AI agents, Large Language Models (LLMs), tool calling, and external API integrations using Python.

I built this project incrementally while studying Hugging Face's `smolagents` framework, experimenting with different agent architectures, local language models, and custom tools.

## Learning Objectives

- Understand the fundamentals of AI agents and their execution strategies.
- Explore different agent types and their approaches to tool execution.
- Integrate local LLMs into Python applications.
- Create custom tools and understand structured tool calling.
- Connect agents to external APIs.
- Build an interactive interface for AI applications.

## Technologies

- **Python 3.11**
- **Hugging Face smolagents**
- **Ollama**
- **Qwen2 7B**
- **LiteLLM**
- **Gradio**
- **Cloudflare Workers AI**
- **pypdf**
- **pytz**

## Implemented Features

The application uses `ToolCallingAgent` with a local Qwen2 7B model and a collection of custom tools.

### Custom Tools

| Tool | Description |
|---|---|
| `add` | Performs basic mathematical operations. |
| `get_current_time_in_timezone` | Retrieves the current time in a specified timezone. |
| `generate_image` | Generates images using Cloudflare Workers AI and FLUX. |
| `read_pdf` | Extracts text from PDF documents. |

### Local LLM Integration

I integrated Ollama to run Qwen2 7B locally and used LiteLLM to connect the model to the `smolagents` framework.

### Interactive Interface

I built a conversational interface with Gradio that allows users to interact with the agent and view generated images.

## Experiments and Technical Decisions

Throughout development, I explored different approaches and integrations, evaluating their behavior and suitability for the project.

### 1. CodeAgent vs. ToolCallingAgent

My initial implementation used `CodeAgent`, which generates Python code to execute tools.

During experimentation with Qwen2 7B through Ollama, I encountered difficulties with code generation and output parsing, including repeated parsing errors and slow executions.

I then tested `ToolCallingAgent`, which uses structured tool calls to invoke available tools.

**Decision:** I selected `ToolCallingAgent` for the implementation because its structured approach was more suitable for my experiments with the local model.

This comparison helped me understand different agent execution strategies and the importance of choosing an architecture according to the capabilities of the selected LLM.

### 2. DuckDuckGo Search Integration

I experimented with `DuckDuckGoSearchTool` to enable web searches through the agent.

The integration required installing the `ddgs` dependency. Although the search tool worked in isolation, I encountered difficulties obtaining results during agent execution.

**Decision:** I excluded the search tool from the final implementation to keep the project focused and avoid an unreliable integration.

### 3. Image Generation API

I integrated Cloudflare Workers AI using the FLUX model.

This experiment allowed me to practice:

- Making HTTP requests to an external API.
- Sending JSON payloads.
- Handling API authentication.
- Decoding Base64 image data.
- Saving generated images locally.

### 4. PDF Text Extraction

I integrated `pypdf` to extract text from PDF documents and expose this functionality as an agent tool.

I also tested the extraction functionality independently using a sample PDF.

## What I Learned

During this project, I explored and practiced:

- AI agent fundamentals and execution workflows.
- Differences between `CodeAgent` and `ToolCallingAgent`.
- Defining custom tools with the `@tool` decorator.
- Structured tool calling.
- Local LLM execution with Ollama.
- Connecting LLMs through LiteLLM.
- Integrating external AI APIs.
- HTTP requests, JSON handling, and Base64 decoding.
- PDF text extraction with Python.
- Building conversational interfaces with Gradio.
- Testing individual components and troubleshooting integration issues.
- Evaluating technical alternatives based on practical results.

## Installation

### Prerequisites

- Python 3.11 or later.
- [Ollama](https://ollama.com/).
- Qwen2 7B model.
- A Cloudflare account with access to Workers AI.

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd agente-smolagents
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the local model

```bash
ollama pull qwen2:7b
```

Make sure Ollama is running before starting the application.

### 5. Configure Cloudflare credentials

Set the following environment variables in PowerShell:

```powershell
$env:CLOUDFLARE_ACCOUNT_ID="your-account-id"
$env:CLOUDFLARE_API_TOKEN="your-api-token"
```

Never commit API credentials to the repository.

## Running the Application

```bash
python main.py
```

Open the local Gradio URL displayed in the terminal.

## Example Prompts

- Add 25 and 17.
- What time is it in America/Sao_Paulo?
- Generate an image of a futuristic city at sunset.
- Read the PDF located at `C:\path\to\document.pdf`.

## Project Structure

```text
agente-smolagents/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Possible Next Steps

- Experiment with additional agent architectures.
- Explore conversational memory.
- Study RAG and document-based question answering.
- Add automated tests.
- Develop more advanced custom tools.

## Project Status

This project was developed as a hands-on learning exercise to practice Python, AI agents, LLMs, and external AI integrations.

The project provided practical experience with agent architectures, custom tools, local language models, and API integrations, while helping me understand the challenges involved in building AI-powered applications.

The implementation represents the scope of the experiments completed during this learning phase.