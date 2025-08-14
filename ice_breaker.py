from typing import Tuple
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from agents.linkedIn_lookup_agent import linkedin_lookup_agent

# from helpers.llm_routers import ChatGitHubRouter
from third_parties.linkedin import scrape_linkedin_profile
from output_parsers import Summary, summary_parser


def ice_break_with(name: str) -> Tuple[Summary, str]:
    linkedin_url = linkedin_lookup_agent(name)
    linkedin_data = scrape_linkedin_profile(linkedin_url, mock=False)

    summary_template = """
        given the Linked information {information} about a person from I want you to create:
        1. a short summary
        2. two interesting facts about them

        \n{format_instructions}
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
        partial_variables={
            "format_instructions": summary_parser.get_format_instructions()
        },
    )

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

    # llm = ChatOpenRouter(
    #     model_name="shisa-ai/shisa-v2-llama3.3-70b:free"
    # )

    # llm = ChatGitHubRouter(model_name="openai/gpt-4o-mini", temperature="0")

    chain = summary_prompt_template | llm | summary_parser

    res: Summary = chain.invoke(input={"information": linkedin_data})

    return res, linkedin_data.get("photoUrl")

    # print("📄 Content:\n", res.content)
    # print("\n📦 Model Name:", res.response_metadata.get("model_name"))
    # print("🔢 Total Tokens Used:", res.usage_metadata.get("total_tokens"))
