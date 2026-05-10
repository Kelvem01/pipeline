import os
from dotenv import load_dotenv
from decouple import config
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

# Carrega as variáveis do .env
load_dotenv()

# Configura a chave da API
os.environ["GROQ_API_KEY"] = config("GROQ_API_KEY")


class Bot:
    def __init__(self):
        self.__chat = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.1
        )
    
    def invoke(self, data):
        prompt = PromptTemplate(
            input_variables=["data"],
            template='''Given the following data, predict the next value:

<data>
{data}
</data>'''
        )
        
        chain = prompt | self.__chat | StrOutputParser()
        response = chain.invoke({"data": data})
        return response