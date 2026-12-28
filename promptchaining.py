from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from pathlib import Path


load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY is missing. Add it to the .env file or set it in the environment.")

model = ChatOpenAI(
    model="openrouter/free",
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
)

#create State
class BlogState(TypedDict):
    title : str
    outline : str
    content : str
    rate : str

#define nodes
def create_outline(state: BlogState) -> BlogState:
    #get title
    title = state['title']

    #llm generate outline
    prompt = f'Generate a detailed outline for a blog on the topic - {title}'
    outline = model.invoke(prompt).content

    #update state
    state['outline'] = outline
    return state

def create_Blog(state: BlogState) -> BlogState:
    #get title
    title = state['title']
    outline = state['outline']

    prompt = f'write a 30 lines blog on the title {title} using the following outline \n {outline}, dont ask questions just return blog'
    blog = model.invoke(prompt).content

    state['content'] = blog
    return state

def rate_blog_on_basis_of_outline(state: BlogState) -> BlogState:
    outline = state['outline']
    blog = state['content']

    prompt = f'on the basis of outline - {outline} rate the blog {blog} in 10 and return only the rate number'
    rate = model.invoke(prompt).content
    state['rate'] = rate
    return state


#create graph
graph = StateGraph(BlogState)

#add nodes
graph.add_node('create_outline',create_outline)
graph.add_node('create_Blog',create_Blog)
graph.add_node('rate_blog_on_basis_of_outline',rate_blog_on_basis_of_outline)

#add edges
graph.add_edge(START,'create_outline')
graph.add_edge('create_outline','create_Blog')
graph.add_edge('create_Blog','rate_blog_on_basis_of_outline')
graph.add_edge('rate_blog_on_basis_of_outline',END)

workflow = graph.compile()
initial_state = {'title': 'Rise of AI in pakistan'}
final_state = workflow.invoke(initial_state)

Path("outline.txt").write_text(final_state['outline'], encoding="utf-8")
Path("blog.txt").write_text(final_state['content'], encoding="utf-8")
print(final_state['outline'])
print('//////////////////////////')
print(final_state['content'])
print('//////////////////////////')
print(final_state['rate'])