import os
import csv
import datetime
import builtins
import sys
import codecs
from unittest.mock import patch

# Force UTF-8 stdout for Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

import main  # Imports src/main.py

# 1. Setup Sample Data
output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)
csv_file = os.path.join(output_dir, "content_analytics_history.csv")

# Create rich sample data to demonstrate Strategic Insights
headers = ["Timestamp", "Topic", "Platform", "Tone", "Audience", "Word Count", "Quality Score", "Sentiment"]
sample_data = [
    [datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "Agentic AI Intro", "YouTube", "Professional", "Developers", "1800", "85/100", "Positive (0.2)"],
    [datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "CrewAI Tutorial", "Blog", "Educational", "Beginners", "2200", "92/100", "Positive (0.3)"],
    [datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "Future of Work", "LinkedIn", "Visionary", "Executives", "1200", "88/100", "Positive (0.4)"],
    [datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "Coding Fails", "Twitter", "Funny", "Devs", "500", "75/100", "Neutral (0.0)"],
    [datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "Advanced RAG", "Blog", "Technical", "Experts", "2500", "95/100", "Positive (0.1)"],
]

print("Generating sample analytics history...")
with open(csv_file, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(sample_data)

# 2. Mock Input to Auto-Export Report
# We want to simulate typing 'y' when asked to export
original_input = builtins.input
def mock_input(prompt):
    print(prompt + "y") # Simulate user typing 'y' and printing it
    return "y"

builtins.input = mock_input

# 3. Operations
print("\nPreviewing Dashboard & Strategic Insights...")
print("-" * 50)

# Temporarily change directory so main.py finds the outputs folder correctly relative to itself
# main.py expects "outputs/" to be in the current working directory.
# Since we are running from inside src/, "outputs/" is actually "../outputs" relative to this file,
# BUT main.py addresses "outputs/..." directly.
# Let's verify where main.py looks. It looks at "outputs/content_analytics_history.csv".
# We should run this script from the project root to match main.py's expected cwd.
# I will adjust the file writing above to write to "outputs/" relative to CWD.

# Actual Logic: call the function
try:
    main.visualize_trends()
except Exception as e:
    print(f"Error during preview: {e}")

print("-" * 50)
print("Preview Complete.")
