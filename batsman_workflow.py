from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from pathlib import Path

class BatsmanState(TypedDict):
    runs : int
    balls: int
    fours: int
    sixes: int

    sr:float
    bpb: float
    boundary_percent:float
    summary : str

def calculate_sr(state:BatsmanState):
    sr = (state['runs']/state['balls'])/100
    return {'sr':sr}

def calculate_bpb(state:BatsmanState):
    bpb = state['balls']/(state['fours']+state['sixes'])
    return {'bpb':bpb}

def calculate_boundary_percent(state:BatsmanState):
    boundary_percent = ((state['fours']*4 + state['sixes']*6)/state['runs'])/100
    return {'boundary_percent':boundary_percent}

def summary(state:BatsmanState):
    summary = f"""
    strike Rate = {state['sr']} \n 
    Balls per Boundary = {state['bpb']} \n
    Boundary percent = {state['boundary_percent']} \n
    Runs = {state['runs']}
    """
    return {'summary':summary}


#graphs
graph = StateGraph(BatsmanState)

graph.add_node('calculate_sr',calculate_sr)
graph.add_node('calculate_bpb',calculate_bpb)
graph.add_node('calculate_boundary_percent',calculate_boundary_percent)
graph.add_node('summary',summary)

#Edges
graph.add_edge(START, 'calculate_sr')
graph.add_edge(START, 'calculate_bpb')
graph.add_edge(START, 'calculate_boundary_percent')

graph.add_edge('calculate_sr','summary')
graph.add_edge('calculate_bpb','summary')
graph.add_edge('calculate_boundary_percent','summary')

graph.add_edge('summary',END)

#WORKFLOW
workflow = graph.compile()

initial_state = {
    'runs' : 100,
    'balls' : 50,
    'fours' : 6,
    'sixes' : 4
}

mywork = workflow.invoke(initial_state)
print(mywork)