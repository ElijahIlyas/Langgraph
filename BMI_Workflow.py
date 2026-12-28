from langgraph.graph import StateGraph,START,END
from typing import TypedDict

class BMIState(TypedDict):
  weight_kg : float
  height_m : float
  bmi: float
  bmi_label : str

#Define Node
def caclulate_bmi(state: BMIState) -> BMIState:
  weight = state['weight_kg']
  height = state['height_m']
  bmi = weight / (height ** 2)

  state['bmi'] = round(bmi,2)
  return state

def bmi_label(state:BMIState) -> BMIState:
  bmi=state['bmi']
  if(bmi < 18.5):
    state['bmi_label'] = 'Underweight'
  elif(bmi < 25):
    state['bmi_label'] = 'Normal'
  elif(bmi < 30):
    state['bmi_label'] = 'Overweight'
  else:
    state['bmi_label'] = 'Obese'

  return state

#Define Graph
graph = StateGraph(BMIState)

#Degine Nodes
graph.add_node('calculate_bmi',caclulate_bmi)
graph.add_node('bmi_label',bmi_label)

#Define Edges
graph.add_edge(START,'calculate_bmi')
graph.add_edge('calculate_bmi','bmi_label')
graph.add_edge('bmi_label',END)

#Compile Graph
workflow = graph.compile()

#Execute the graph
initial_state={'weight_kg':80,'height_m':1.73}
final_state = workflow.invoke(initial_state)
print(final_state)

#Show graph
from IPython.display import Image
Image(workflow.get_graph().draw_mermaid_png())