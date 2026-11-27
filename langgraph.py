from langgraph import stategraph, start, end
from dotenv import load_dotenv
from typing import typeddict
from langchain import ChatOpenAI

load_dotenv()

model = ChatOpenAI(model_name= "gpt-3.5-turbo", temperature= 0.9)

class Data(typeddict):
    age: int
    name : str
    bmi : int | None
    
def get_bmi(data: Data):
    bmi = data['age'] / (data['name'] ** 2)
    prompt = f"Hello {data['name']}, is this bmi good {bmi}"
    result = model.invoke(prompt)
    data['bmi'] = bmi
    return result.content
    
    
graph = stategraph(Data)

graph.add_node('get_bmi', get_bmi )
graph.add_edge('start', 'get_bmi')
graph.add_edge('get_bmi', 'end')

workflow = graph.compile()

data1 = {
    'age': 25,
    'name': 1.75
}

final_result = workflow.invoke(data1)



