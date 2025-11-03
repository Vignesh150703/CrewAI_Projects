from crewai_tools import YoutubeChannelSearchTool
import os

try:
    yt_tool = YoutubeChannelSearchTool(
        youtube_channel_handle='@krishnaik06',
        api_key=os.getenv("YOUTUBE_API_KEY")  # Load the API key from the environment
    )
except Exception as e:
    print(f"Error initializing YoutubeChannelSearchTool: {e}")