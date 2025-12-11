# AI Frontier: Agentic Content Production Workflow

## Project Mission
Exploring the cutting edge of artificial intelligence, specifically focusing on agentic AI, autonomy, and workflow transformation. This project implements an automated content production pipeline using AI agents.

## Architecture
We utilize a sophisticated multi-agent system to automate the content production pipeline:
1.  **Trend Monitoring**: Research agents monitor AI news and trends.
2.  **Content Planning**: Planning agents generate video topics and outlines.
3.  **Script Writing**: Scriptwriter agents produce detailed scripts with platform-specific formatting.
4.  **Fact Verification**: Fact Checker agents verify verify all claims against live data.
5.  **Visual Strategy**: Visual Content Directors suggest B-roll and diagrams.
6.  **Review**: QA agents review content for accuracy, flow, and brand voice.
7.  **Optimization Engine**: **NEW!** Advanced analytics including Reading Level (Flesch-Kincaid), Sentiment Analysis, Subjectivity Scoring, and content quality grading.
    -   **Strategic Insights**: AI-driven analysis of your best platforms and tones.
    -   **Report Export**: Generate comprehensive Markdown reports of your content history.
    -   **Visual Trend Dashboard**: View historical quality trends directly in the CLI.
    -   **Smart Recommendations**: Automated tips to improve readability and engagement.
    -   **Historical Analytics**: Tracks performance over time in a CSV log.
    -   **Word Count & Duration**: Estimations for video length or reading time.
    -   **Reading Level**: Grade level assessment for target audience matching.
    -   **Sentiment**: Positive/Negative tone analysis.
    -   **Quality Score**: Automated scoring (0-100) based on complexity and depth.

## Tech Stack
-   **Orchestration**: CrewAI (Sequential Process)
-   **Agents**: OpenAI GPT-4 / Gemini (via API)
-   **Analytics**: TextBlob & TextStat
-   **Search**: DuckDuckGo (via LangChain)
-   **Error Handling**: Robust input validation and API failure management

## Setup
1.  Install dependencies: `pip install -r requirements.txt`
2.  Set up environment variables in `.env` (OPENAI_API_KEY, SERPER_API_KEY, etc.)
3.  Run the workflow: `python src/main.py`

## Troubleshooting
**PowerShell Security Error**:
If you see an error like `running scripts is disabled on this system`, run this command in Administrator PowerShell to allow script execution:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Or run the script using: `powershell -ExecutionPolicy Bypass -File src/main.py`
