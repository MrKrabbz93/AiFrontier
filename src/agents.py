from crewai import Agent
from langchain_community.tools import DuckDuckGoSearchRun

search_tool = DuckDuckGoSearchRun()

class ContentAgents:
    def researcher(self):
        return Agent(
            role='AI Trend Researcher',
            goal='Identify emerging AI technologies, specifically agentic workflows and autonomous systems',
            backstory='You are an expert analyst who monitors the pulse of the AI industry. You excel at finding breaking news and deep technical breakthroughs that others miss.',
            tools=[search_tool],
            verbose=True
        )

    def writer(self):
        return Agent(
            role='Technical Content Creator',
            goal='Transform research findings into engaging, educational YouTube video scripts',
            backstory='You are a skilled tech communicator who can explain complex agentic AI concepts to a developer and tech-enthusiast audience. You write in the style of "AI Revolution" but with a deeper focus on implementation.',
            verbose=True
        )

    def editor(self):
        return Agent(
            role='Content Quality Analyst',
            goal='Ensure accuracy, flow, and engagement of the script',
            backstory='You are a meticulous editor who ensures the content is technically accurate and follows the channel\'s "AI Frontier" brand voice.',
            verbose=True
        )

    def fact_checker(self):
        return Agent(
            role='Fact Checker',
            goal='Verify all factual claims in the script against reliable sources',
            backstory='You are a skeptical researcher who checks every statistic, quote, and technical claim. You ensure the content is free of hallucinations and misinformation.',
            tools=[search_tool],
            verbose=True
        )

    def visual_suggester(self):
        return Agent(
            role='Visual Content Director',
            goal='Design a visual strategy to accompany the script',
            backstory='You are a creative director who visualizes complex technical concepts. You suggest diagrams, B-roll footage, and screen recordings that make the content easier to understand.',
            verbose=True
        )
