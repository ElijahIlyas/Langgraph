from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY is missing. Add it to the .env file or set it in the environment.")

model = ChatOpenAI(
    model="openrouter/free",
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
)

class LLMState(TypedDict):
    question : str
    answer : str

def llm_qa(state: LLMState) -> LLMState:
    question = state['question']
    prompt = f'Answer the following question {question}'
    answer = model.invoke(prompt).content
    state['answer'] =answer
    return state

graph = StateGraph(LLMState)

graph.add_node('llm_qa',llm_qa)

graph.add_edge(START, 'llm_qa')
graph.add_edge('llm_qa',END)

app = graph.compile()
result = app.invoke({"question": "What is a LangGraph edge?"})
print(result["answer"])