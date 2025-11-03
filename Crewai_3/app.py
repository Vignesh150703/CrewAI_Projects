from crewai import Agent, Task, Crew, LLM
from crewai_tools import SerperDevTool
import os
import time
from litellm import RateLimitError
from dotenv import load_dotenv

load_dotenv()


openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
if not openrouter_api_key:
    raise ValueError("OPENROUTER_API_KEY not found in .env file or is invalid.")
os.environ["OPENROUTER_API_KEY"] = openrouter_api_key
os.environ["OPENROUTER_MODEL_NAME"] = "openrouter/deepseek-chat"


topic = "Medical Industry using Generative AI"

# Initialize LLM with GROQ provider
llm = LLM(
    model="openrouter/deepseek/deepseek-r1",
    base_url="https://openrouter.ai/api/v1",
    api_key=openrouter_api_key
)

# Tool for web search
search_tool = SerperDevTool(n=5)

# Agent 1: Research Analyst
senior_research_analyst = Agent(
    role="Senior Research Analyst",
    goal=f"Research, analyze, and provide recommendations on the topic: {topic}",
    backstory=(
        "You are a senior research analyst at a top firm. "
        "You excel at using tools like Serper for fact-checking, identifying trends, and compiling structured reports."
    ),
    allow_delegation=True,
    verbose=False,
    llm=llm,
    tools=[search_tool]
)

# Agent 2: Content Creator
content_creator = Agent(
    role="Content Creator",
    goal=f"Create a social media post or blog based on the research about: {topic}",
    backstory=(
        "You are a creative content expert who turns complex insights into engaging content. "
        "You maintain accuracy and clarity while being audience-friendly."
    ),
    allow_delegation=False,
    verbose=False,
    llm=llm
)

# Task 1: Research
research_task = Task(
    description=f"""
        1. Conduct comprehensive research on the topic: {topic}, including:
           - Recent developments and news
           - Key industry trends and innovations
           - Expert opinions and perspectives
           - Statistical data and market analysis
        2. Evaluate source credibility and fact-check all information
        3. Organize and present findings clearly
        4. Include all citations and sources
    """,
    expected_output="""
        A detailed research report containing:
        - Executive summary and key findings
    """,
    agent=senior_research_analyst
)

# Task 2: Writing
writing_task = Task(
    description="""
        Using the research brief, create an engaging blog post that:
        1. Makes the technical content accessible
        2. Maintains factual accuracy and citations
        3. Includes:
           - Attention-grabbing introduction
    """,
    expected_output="""
        A markdown-formatted blog post:
        - Well-structured with H1 for title and H3 for sub-sections
    """,
    agent=content_creator,
    output_file="content_post.md"
)

# Define the Crew
crew = Crew(
    agents=[senior_research_analyst, content_creator],
    tasks=[research_task, writing_task],
    verbose=False
)

# Run the Crew process
try:
    result = crew.kickoff(inputs={"topic": topic})
    print(result)
except RateLimitError as e:
    print("Rate limit hit. Waiting 20 seconds before retrying...")
    time.sleep(20)
    result = crew.kickoff(inputs={"topic": topic})
    print(result)