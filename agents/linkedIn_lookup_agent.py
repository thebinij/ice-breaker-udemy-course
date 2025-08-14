from dotenv import load_dotenv

load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import ( create_react_agent, AgentExecutor )
from langchain import hub

# from helpers.llm_routers import ChatGitHubRouter
from langchain_google_genai import ChatGoogleGenerativeAI
from tools.tools import get_profile_url_tavily

def linkedin_lookup_agent(name: str) -> str:
    # llm = ChatGitHubRouter(model_name="openai/gpt-4o-mini", temperature="0")
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    template = """given the full name {name_of_person} I want to get it me a link to their linkedin profile page. Your answer should contain only a URL"""
    prompt_template = PromptTemplate(
        template=template, input_variables=["name_of_person"]
    )

    tools_for_agent = [
        Tool(
            name="Tool to Crawl Google for LinkedIn or X profile page",
            func=get_profile_url_tavily,
            description="useful for when you need get the Linkedin Page URL"
        )
    ]

    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(llm=llm, tools=tools_for_agent, prompt=react_prompt)
    agent_executor = AgentExecutor(agent=agent,tools=tools_for_agent, verbose=False)

    result = agent_executor.invoke(
        input={"input": prompt_template.format_prompt(name_of_person=name)}
    )

    linkedin_profile_url = result["output"]

    return linkedin_profile_url
