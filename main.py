from langchain_community.utilities import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.agent_toolkits import create_sql_agent
from langchain_core.runnables import RunnableLambda
from dotenv import load_dotenv



load_dotenv()

db= SQLDatabase.from_uri("sqlite:///chinook.db")

llm= ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)

agent=create_sql_agent(llm=llm, db=db, verbose=True, agent_type="zero-shot-react-description")

prompt=ChatPromptTemplate([("system", "You are an AI assistant that answers questions by generating SQL queries. Only generate SELECT queries. Never modify the database."), ("human", "{inputs}")])

inputs=input("what are you looking for: ")

def dict_maker(inputs:str)->dict:
    return {"inputs" : inputs}

dict_maker_runnable=RunnableLambda(dict_maker)

runnable_sequence= dict_maker_runnable | prompt | agent 

res=runnable_sequence.invoke(inputs)

print(res["output"])