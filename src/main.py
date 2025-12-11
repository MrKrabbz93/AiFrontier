import os
import signal
# Windows compatibility patch for crewai
# Define typical Unix signals if they are missing
for sig in ['SIGHUP', 'SIGTSTP', 'SIGQUIT', 'SIGCONT', 'SIGUSR1', 'SIGUSR2', 'SIGPIPE', 'SIGALRM', 'SIGTERM', 'SIGSTOP']:
    if not hasattr(signal, sig):
        setattr(signal, sig, 1) # Dummy value

from crewai import Crew, Process
from agents import ContentAgents
from tasks import ContentTasks

# Warning: Ensure you have set your OPENAI_API_KEY in your environment variables.
# os.environ["OPENAI_API_KEY"] = "sk-..."

def run_workflow(topic):
    agents = ContentAgents()
    tasks = ContentTasks()

import datetime
import re
import json
import csv
import textstat
from textblob import TextBlob
import plotext as plt
import pandas as pd

# ... (imports remain the same)

def run_workflow(topic, tone, target_audience, platform):
    agents = ContentAgents()
    tasks = ContentTasks()

    # Instantiate Agents
    researcher_agent = agents.researcher()
    writer_agent = agents.writer()
    fact_checker_agent = agents.fact_checker()
    visual_agent = agents.visual_suggester()
    editor_agent = agents.editor()

    # Instantiate Tasks
    research = tasks.research_task(researcher_agent, topic)
    writing = tasks.script_task(writer_agent, topic, tone, target_audience, platform)
    fact_checking = tasks.fact_check_task(fact_checker_agent, writing)
    visuals = tasks.visual_task(visual_agent, writing, platform)
    review = tasks.review_task(editor_agent)

    # Context threading
    writing.context = [research]
    fact_checking.context = [writing]
    visuals.context = [writing]
    review.context = [writing, fact_checking, visuals]

    # Create Crew
    crew = Crew(
        agents=[researcher_agent, writer_agent, fact_checker_agent, visual_agent, editor_agent],
        tasks=[research, writing, fact_checking, visuals, review],
        process=Process.sequential,
        verbose=True
    )

    try:
        result = crew.kickoff()
        return result
    except Exception as e:
        return f"Error executing workflow: {str(e)}"

def analyze_content(content, platform, topic=""):
    word_count = len(content.split())
    blob = TextBlob(content)
    
    # Flesch-Kincaid Grade Level
    try:
        reading_level = textstat.flesch_kincaid_grade(content)
        reading_ease = textstat.flesch_reading_ease(content)
    except:
        reading_level = "N/A"
        reading_ease = 0

    # Sentiment Analysis
    sentiment_score = blob.sentiment.polarity # -1.0 to 1.0
    subjectivity_score = blob.sentiment.subjectivity # 0.0 to 1.0
    
    sentiment_label = "Neutral"
    if sentiment_score > 0.1: sentiment_label = "Positive"
    elif sentiment_score < -0.1: sentiment_label = "Negative"

    metrics = {
        "Word Count": word_count,
        "Reading Level (Grade)": reading_level,
        "Reading Ease": f"{reading_ease} (Higher is easier)",
        "Sentiment": f"{sentiment_label} ({round(sentiment_score, 2)})",
        "Subjectivity": f"{round(subjectivity_score, 2)} (0=Fact, 1=Opinion)"
    }
    
    # Simple Quality Score (0-100)
    # Penalize extremely low reading ease (too complex) or extremely short content
    quality_score = 100
    if word_count < 200: quality_score -= 20
    if isinstance(reading_ease, (int, float)):
        if reading_ease < 30: quality_score -= 10
        if reading_ease > 90: quality_score -= 5 # Maybe too simple
    
    metrics["AI Quality Score"] = f"{quality_score}/100"
    
    # Generate Recommendations
    recommendations = []
    if quality_score < 70:
        recommendations.append("⚠️ Overall Quality is low. Consider reviewing the depth and flow.")
    if isinstance(reading_ease, (int, float)) and reading_ease < 40:
        recommendations.append("🔍 Content is very complex. Try simpler sentences for broader appeal.")
    if sentiment_label == "Negative" and tone != "Critical": # assuming tone variable access or generic check
        recommendations.append("🎭 Sentiment is negative. Ensure this matches your intended tone.")
    if word_count < 300:
        recommendations.append("📏 Content is quite short. Consider expanding on key points.")
    
    metrics["_recommendations"] = recommendations # Hidden key for logic

    # Keyword Density (if topic is provided)
    if topic:
        # Simple normalization
        normalized_content = content.lower()
        normalized_topic = topic.lower()
        count = normalized_content.count(normalized_topic)
        if word_count > 0:
            density = round((count / word_count) * 100, 2)
            metrics[f"Keyword Density ('{topic}')"] = f"{density}% ({count} matches)"

    if platform.lower() == 'youtube':
        # Approx 150 words per minute for speaking
        est_minutes = round(word_count / 150, 1)
        metrics["Est. Video Duration"] = f"{est_minutes} mins"
    elif platform.lower() == 'twitter':
        # Rough estimate for tweets based on double newlines
        tweet_count = content.count('\n\n') + 1 
        metrics["Est. Tweet Count"] = tweet_count
    else:
        # Approx 250 words per minute for reading
        est_minutes = round(word_count / 250, 1)
        metrics["Est. Reading Time"] = f"{est_minutes} mins"
        
    return metrics

def log_analytics(metrics, topic, platform, tone="N/A", audience="N/A"):
    log_file = "outputs/content_analytics_history.csv"
    file_exists = os.path.isfile(log_file)
    
    # Flatten metrics for CSV (remove complex strings or lists if needed)
    # For simplicity, we just log key numeric/string fields
    row = {
        "Timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Topic": topic,
        "Platform": platform,
        "Tone": tone,
        "Audience": audience,
        "Word Count": metrics.get("Word Count"),
        "Quality Score": metrics.get("AI Quality Score"),
        "Sentiment": metrics.get("Sentiment")
    }
    
    with open(log_file, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=row.keys())
        if not file_exists:
            writer.writeheader()
        writer.writeheader()
        writer.writerow(row)

def visualize_trends():
    log_file = "outputs/content_analytics_history.csv"
    if not os.path.exists(log_file):
        print("\n❌ No analytics history found yet. Run some generations first!")
        return

    try:
        df = pd.read_csv(log_file)
        
        # Clean quality score "95/100" -> 95
        df['Score_Val'] = df['Quality Score'].apply(lambda x: int(x.split('/')[0]) if isinstance(x, str) else 0)
        
        print("\n[Trends] Historical Performance Summary")
        print("=================================")
        print(df.groupby('Platform')['Score_Val'].agg(['mean', 'count']).round(1))
        
        print("\n[Stats] Quality Trend Graph")
        try:
            dates = df['Timestamp'].tolist()
            scores = df['Score_Val'].tolist()
            
            plt.clf()
            plt.date_form('Y-m-d H:M:S')
            plt.plot(dates, scores, marker="dot")
            plt.title("AI Quality Score Over Time")
            plt.xlabel("Date")
            plt.ylabel("Score")
            plt.show()
        except Exception as e:
            print(f"(Graphing skipped: need more data points or plotext issue: {e})")

        # Strategic Insights
        print("\n[Strategy] Strategic Insights")
        print("====================")
        
        # Best Platform
        best_plat = df.groupby('Platform')['Score_Val'].mean().idxmax()
        avg_score = df.groupby('Platform')['Score_Val'].mean().max()
        print(f"[Best] Best Performing Platform: {best_plat} (Avg Score: {avg_score:.1f})")
        
        # Best Tone (if available)
        if 'Tone' in df.columns:
             # Filter out NaNs
            valid_tones = df[df['Tone'].notna()]
            if not valid_tones.empty:
                best_tone = valid_tones.groupby('Tone')['Score_Val'].mean().idxmax()
                print(f"[Best] Best Performing Tone: {best_tone}")
        
        # Export Option
        exp = input("\nExport this report to Markdown? (y/n): ")
        if exp.lower() == 'y':
            report_file = f"outputs/analytics_report_{datetime.datetime.now().strftime('%Y%m%d')}.md"
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(f"# AI Frontier Analytics Report\n")
                f.write(f"Generated: {datetime.datetime.now()}\n\n")
                f.write(f"## High Level Metrics\n")
                f.write(f"- **Total Generations**: {len(df)}\n")
                f.write(f"- **Average Quality Score**: {df['Score_Val'].mean():.1f}\n")
                f.write(f"- **Best Platform**: {best_plat}\n\n")
                f.write(f"## Platform Breakdown\n")
                f.write(df.groupby('Platform')['Score_Val'].describe().to_markdown())
            print(f"[Done] Report exported to {report_file}")
            
    except Exception as e:
        print(f"Error visualizing trends: {e}")

if __name__ == "__main__":
    print("Welcome to AI Frontier Content Generator (v4.0 - Strategic Intelligence)")
    
    # Check for API Key
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not found. Please set it in your .env file or environment variables.")
        exit(1)

    while True:
        print("\nMain Menu:")
        print("  [1] [Go] Generate New Content")
        print("  [2] [Trends] View Analytics Trends")
        print("  [3] [Exit] Exit")
        
        choice = input("Select option (1-3): ")
        
        if choice == '3':
            print("Goodbye!")
            break
            
        elif choice == '2':
            visualize_trends()
            
        elif choice == '1':
            # Collect Inputs
            topic = input("\n1. Enter the video/content topic: ")
            if not topic:
                print("Topic cannot be empty.")
                continue
                
            tone = input("2. Desired Tone (e.g., High-Energy, Professional, Funny): ") or "Professional and Visionary"
            audience = input("3. Target Audience (e.g., Developers, General Public, Investors): ") or "Tech Enthusiasts"
            
            print("\nSelect Platform:")
            print("  [1] YouTube (Default)")
            print("  [2] Blog Post")
            print("  [3] Twitter Thread")
            print("  [4] LinkedIn Article")
            plat_choice = input("4. Choose platform (1-4): ")
            
            platform_map = {'1': 'YouTube', '2': 'Blog', '3': 'Twitter', '4': 'LinkedIn'}
            platform = platform_map.get(plat_choice, 'YouTube')
                
            print(f"\n[Go] Launching Crew for '{topic}'...")
            print(f"   Targeting: {audience} | Tone: {tone} | Platform: {platform}\n")

            result = run_workflow(topic, tone, audience, platform)
            
            # Analyze Output
            metrics = analyze_content(result, platform, topic)
            print("\n[Stats] Advanced Content Analysis:")
            for k, v in metrics.items():
                if not k.startswith("_"): # Skip hidden keys
                    print(f"   {k}: {v}")
                    
            if metrics["_recommendations"]:
                print("\n💡 Optimization Tips:")
                for rec in metrics["_recommendations"]:
                    print(f"   - {rec}")
                    
    # Log Analytics
    try:
        log_analytics(metrics, topic, platform, tone, audience)
        print("\n[Trends] Analytics logged to history.")
    except Exception as e:
        print(f"   (Failed to log analytics: {e})")
            
    # Versioned Output
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    sanitized_topic = re.sub(r'[^a-zA-Z0-9]', '_', topic)[:30]
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    
    filename = f"{timestamp}_{sanitized_topic}.md"
    output_path = os.path.join(output_dir, filename)
    
    try:
        with open(output_path, "w", encoding='utf-8') as f:
            f.write(result)
        print(f"\n[Done] Workflow completed successfully.")
        print(f"[File] Script saved to: {output_path}")
        print("\n" + "="*50)
    except Exception as e:
        print(f"Failed to write output file: {e}")
