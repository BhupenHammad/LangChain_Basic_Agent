from langchain_community.tools import DuckDuckGoSearchRun
import requests
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub
from langchain_core.tools import tool
from dotenv import load_dotenv


load_dotenv()

search_tool = DuckDuckGoSearchRun()

@tool
def wether(city: str) -> str:
    """
    This tool fetches the current weather for a given location.
    Only give the weather information, nothing else.
    """
    url = f"https://api.weatherapi.com/v1/current.json?key=785426f40d4f4592aef1018212512&q={city}"
    response = requests.get(url)
    return response.json()

@tool
def get_music(query: str) -> str:
    """
    This tool searches for music (songs, albums, artists) and returns a YouTube link for the best match.
    """
    search_query = query.replace(" ", "+")
    url = f"https://www.youtube.com/results?search_query={search_query}"
    return f"Here’s your music search result on YouTube: {url}"


model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")
prompt = hub.pull("hwchase17/react")

agent = create_react_agent(
    llm=model,
    tools=[search_tool, wether, get_music],
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool, wether, get_music],
    verbose=True,
    handle_parsing_errors=True  
)

response = agent_executor.invoke({"input": "give the weather in indore"})
print(response['output'])
