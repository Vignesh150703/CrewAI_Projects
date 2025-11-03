from crewai import Agent
from dotenv import load_dotenv
from tool import tool
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
import os
# os.environ["GOOGLE_API_KEY"] = "GOOGLE_API_KEY"
llm=ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    verbose=True,
    temperature=0.5,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)


news_researcher=Agent(
    role="Senior researcher",
    goal="uncover the secrets of the {topic} trending techs",
    verbose=True,
    memory=True,
    backstory=("driven by curiosity"
    "innovative and creative"
    "passionate about technology"),
    tools=[tool],
    llm=llm,
    allow_deligation=True
)

news_writer=Agent(
    role="Writer",
    goal="write a blog post about the {topic} trending techs",
    verbose=True,
    memory=True,
    backstory=("driven by curiosity"
    "innovative and creative"
    "passionate about technology"),
    tools=[tool],
    llm=llm,
    allow_deligation=False
)