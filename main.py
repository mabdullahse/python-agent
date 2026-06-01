from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent
from tools import search_tool, wiki_tool, save_tool

load_dotenv()

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]
    

llm = ChatGroq(model="llama-3.1-8b-instant")
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

system_prompt = (
    "You are a research assistant that will help generate a research paper. "
    "Answer the user query and use necessary tools. "
    "Wrap the output in this format and provide no other text.\n"
    f"{parser.get_format_instructions()}"
)

tools = [search_tool, wiki_tool, save_tool]
agent = create_agent(model=llm, tools=tools, system_prompt=system_prompt)

query = input("What can i help you research? ")
raw_response = agent.invoke({"messages": [{"role": "user", "content": query}]})

try:
    final_text = ""
    for message in reversed(raw_response.get("messages", [])):
        content = getattr(message, "content", "")
        if isinstance(content, str) and content.strip():
            final_text = content.strip()
            break
        if isinstance(content, list):
            text_parts = [
                part.get("text", "")
                for part in content
                if isinstance(part, dict) and part.get("type") == "text"
            ]
            if text_parts:
                final_text = "\n".join(text_parts).strip()
                break

    if not final_text:
        raise ValueError("No text output found in agent response")

    structured_response = parser.parse(final_text)
    print(structured_response)
except Exception as e:
    print("Error parsing response", e, "Raw Response - ", raw_response)