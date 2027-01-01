import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage,ToolMessage
from langchain_core.tools import tool,BaseTool

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

llm = ChatOpenAI(
    model=os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini"),
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

@tool
def calculator (arg_1 : float ,arg_2 : float , operation : str ) -> str:
    """This tool takes two float numbers and one operation as arguments. 
    Based on the operation it performs the calculation and returs the string of resultant float 
    Operations = 1, addition 2, subtraction 3, multiplication 4, division"""
    if operation=="addition":
        return str(arg_1 + arg_2)
    if operation=="subtraction":
        return str(arg_1 - arg_2)
    if operation=="multiplication":
        return str(arg_1 * arg_2)
    if operation=="division":
        if arg_2==0:
            return f"Can't divide by zero."
        else:
            return str(arg_1 / arg_2)

tool_list= [calculator]   
tool_map = {tool.name: tool for tool in tool_list}
model = llm.bind_tools(tool_list)

