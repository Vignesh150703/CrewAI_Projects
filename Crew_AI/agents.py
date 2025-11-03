from crewai import Agent,LLM
from tools import yt_tool
from dotenv import load_dotenv
load_dotenv()
import os
os.environ["GROQ_API_KEY"]=""


llm = LLM(
    model="groq/gemma2-9b-it",
    temperature=0.7
)



blog_researcher=Agent(
    role="Blog Researcher for youtube channel",
    goal="Research and write a blog post for a topic {topic} from youtube channel.",
    tools=[yt_tool],
    memory=True,
    verbose=True,
    backstory=(
        "You are a blog researcher for a youtube channel. You are responsible for researching and writing blog posts about the latest trends in AI. "
        "You have access to the latest research papers, articles, and news about AI. You are also responsible for ensuring that the blog posts are "
        "engaging and informative for the audience."
    ),
    llm=llm,
    allow_delegation=True)

blog_writer=Agent(
    role="Blog Writer for youtube channel",
    goal="Write a blog post for a topic {topic} from youtube channel.",
    tools=[yt_tool],
    memory=True,
    verbose=True,
    backstory=(
        "You are a blog writer for a youtube channel. You are responsible for writing blog posts about the latest trends in AI. "
        "You have access to the latest research papers, articles, and news about AI. You are also responsible for ensuring that the blog posts are "
        "engaging and informative for the audience."
    ),
    llm=llm,
    allow_delegation=False)