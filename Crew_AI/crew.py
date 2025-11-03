from crewai import Crew,Process
from agents import blog_researcher, blog_writer
from tasks import research_task, write_task

crew=Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
    memory=False,
    cache=False,
    max_rpm=50,
    share_crew=True
)

retries = 3
for attempt in range(retries):
    try:
        # Ensure search_query is a valid string
        result = crew.kickoff(inputs={"topic": "AI VS ML VS DL vs Data Science", "search_query": "What is AI"})
        print(result)
        break
    except ServiceUnavailableError as e:
        print(f"Attempt {attempt + 1} failed: {e}")
        if attempt < retries - 1:
            time.sleep(5)  # Wait before retrying
        else:
            print("Service is unavailable. Please try again later.")