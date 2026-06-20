from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from tools import web_search, scrape_url

# Load environment variables
load_dotenv()

# =========================
# LLM Setup (Gemini)
# =========================

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# =========================
# Search Agent
# =========================

def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )

# =========================
# Reader Agent
# =========================

def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )

# =========================
# Writer Chain
# =========================

writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert research writer. Write clear, structured and insightful reports."
    ),
    (
        "human",
        """
Write a detailed research report on the topic below.

Topic:
{topic}

Research Gathered:
{research}

Structure the report as:

1. Introduction

2. Key Findings
   - Minimum 3 detailed findings
   - Explain each finding clearly

3. Conclusion

4. Sources
   - List all URLs found in the research

The report should be:
- Detailed
- Professional
- Factual
- Easy to understand
"""
    ),
])

writer_chain = writer_prompt | llm | StrOutputParser()

# =========================
# Critic Chain
# =========================

critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a strict research critic. Evaluate reports honestly and provide constructive feedback."
    ),
    (
        "human",
        """
Review the research report below.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- Point 1
- Point 2

Areas to Improve:
- Point 1
- Point 2

One Line Verdict:
Your final verdict here
"""
    ),
])

critic_chain = critic_prompt | llm | StrOutputParser()


