from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize the model
groq_api_key = os.getenv("GROQ_API_KEY")
model = ChatGroq(
    model="Gemma2-9b-It", 
    groq_api_key=groq_api_key
)

# Create prompt template
system_template = "Translate the following into: {language}"
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", system_template),
        ("user", "{input_text}")
    ]
)

parser = StrOutputParser()

# Create chain
chain = prompt_template | model | parser

# App definition - simplified to avoid OpenAPI issues
app = FastAPI(
    title="Langchain Server", 
    version="1.0", 
    description="A simple API server for Langchain applications"
)

# Adding chain routes with minimal configuration
add_routes(app, chain, path="/chain")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

