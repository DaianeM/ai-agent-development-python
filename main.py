from smolagents import ToolCallingAgent, LiteLLMModel, tool
from pypdf import PdfReader
import gradio as gr
import os
import json
import base64
import urllib.request
import datetime
import pytz

@tool
def add(a: int, b: int) -> int:
    """
    Adds two integers.

    Args:
        a: First integer.
        b: Second integer.
    """
    return a + b


@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """
    Gets the current local time in a specified timezone.

    Args:
        timezone: A valid timezone, such as 'America/Sao_Paulo' or 'Europe/London'.
    """
    try:
        tz = pytz.timezone(timezone)
        local_time = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")

        return f"The current local time in {timezone} is: {local_time}"

    except Exception as e:
        return f"Error fetching time for timezone '{timezone}': {str(e)}"


@tool
def read_pdf(file_path: str) -> str:
    """
    Extracts text content from a PDF file.

    Args:
        file_path: The path to the PDF file.
    """
    try:
        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        if not text.strip():
            return "No readable text found in the PDF."

        return text[:10000]

    except Exception as e:
        return f"Error reading PDF: {str(e)}"


@tool
def generate_image(prompt: str) -> str:
    """
    Generates an image from a text description using Cloudflare Workers AI.

    Args:
        prompt: A detailed description of the image to generate.

    Returns:
        A message containing the path of the generated image.
    """
    account_id = os.environ["CLOUDFLARE_ACCOUNT_ID"]
    api_token = os.environ["CLOUDFLARE_API_TOKEN"]

    url = (
        f"https://api.cloudflare.com/client/v4/accounts/"
        f"{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell"
    )

    payload = {
        "prompt": prompt,
        "steps": 4
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read())

    image_data = base64.b64decode(result["result"]["image"])

    image_path = os.path.abspath("generated_image.jpg")

    with open(image_path, "wb") as image_file:
        image_file.write(image_data)

    return "Image generated successfully."


# 1.Language model configuration
model = LiteLLMModel(
    model_id="ollama_chat/qwen2:7b",
    api_base="http://127.0.0.1:11434",
    api_key="ollama",
    num_ctx=2048,
)

# 2. Agent creation
agent = ToolCallingAgent(
    tools=[
    add,
    get_current_time_in_timezone,
    generate_image,
    read_pdf
    ],
    model=model,
    max_steps=3,
)

def chat_with_agent(message, history):
    image_path = os.path.abspath("generated_image.jpg")

    try:
        previous_timestamp = os.stat(image_path).st_mtime_ns
    except FileNotFoundError:
        previous_timestamp = None

    response = agent.run(message)

    try:
        current_timestamp = os.stat(image_path).st_mtime_ns
    except FileNotFoundError:
        current_timestamp = None

    generated_image = (
        image_path
        if current_timestamp is not None
        and current_timestamp != previous_timestamp
        else None
    )

    return str(response), generated_image


with gr.Blocks() as demo:
    gr.ChatInterface(
        fn=chat_with_agent,
        title="Agente de IA",
        description="An AI agent powered by a local LLM and custom tools.",
        additional_outputs=[
            gr.Image(label="Imagem gerada", type="filepath")
        ]
    )

if __name__ == "__main__":
    demo.launch()
