from crewai import Task
from tools import yt_tool
from agents import blog_researcher, blog_writer

research_task = Task(
    description=(
        "Search for the topic '{topic}' on the YouTube channel and research it."
    ),
    agent=blog_researcher,
    tools=[yt_tool],
    expected_output="A comprehensive blog post that includes insights from the video."
)

write_task = Task(
    description=(
        "Write a blog post for the topic '{topic}' based on the research from the YouTube channel."
    ),
    agent=blog_writer,
    tools=[yt_tool],
    expected_output="A comprehensive blog post that includes insights from the video.",
    output_file="blog_post.md",
)