from crewai import Task

class ContentTasks:
    def research_task(self, agent, topic):
        return Task(
            description=f'Conduct comprehensive research on the topic: "{topic}". Focus on recent breakthroughs, key players, and technical details. Identify 3-5 key takeaways for a video.',
            expected_output='A detailed research report with references, key statistics, and a summary of the technical concepts.',
            agent=agent
        )

    def script_task(self, agent, topic, tone, target_audience, platform):
        if platform.lower() == 'blog':
            format_instruction = "Write a comprehensive technical blog post. Include an engaging title, SEO-optimized meta description, proper H2/H3 headings, code snippets (if applicable), and a conclusion. Target length: 1,500 - 2,500 words for optimal SEO."
        elif platform.lower() == 'twitter':
            format_instruction = "Write a viral Twitter thread (12-15 tweets). Strictly limit each tweet to 280 characters. Start with a hook, use emojis, keep tweets concise, and end with a call-to-share."
        elif platform.lower() == 'linkedin':
            format_instruction = "Write a professional LinkedIn article or long-form post. Focus on business value, professional insights, and end with an engagement question. Target length: 1,000 - 1,500 words."
        else: # Default to YouTube
            format_instruction = "The script should be 10-12 minutes long (spoken), approx. 1,500-2,000 words. Include an engaging hook, a 'What You Will Learn' section, deep dive segments, and a conclusion with a call to action. Format for a teleprompter."

        return Task(
            description=f'Create content for {platform} based on the research report for the topic: "{topic}". \nTarget Audience: {target_audience}.\nTone: {tone}.\n\nInstructions: {format_instruction}',
            expected_output=f'A high-quality {platform} content piece formatted in Markdown.',
            agent=agent
        )

    def review_task(self, agent):
        return Task(
            description='Review the drafted script for technical accuracy, engagement, and flow. Suggest specific improvements or edits.',
            expected_output='A critiqued and polished version of the script, ready for production.',
            agent=agent
        )

    def fact_check_task(self, agent, script_content):
        return Task(
            description='Analyze the drafted script. Verify all facts, numbers, and technical claims. Flag any inaccuracies and provide corrected information with sources.',
            expected_output='A fact-check report listing verified claims and any corrections needed.',
            agent=agent
        )

    def visual_task(self, agent, script_content, platform):
        if platform.lower() == 'youtube':
            instruction = "Suggest specific B-roll, diagrams, and screen recordings for each section of the video."
        elif platform.lower() == 'blog':
            instruction = "Suggest a Featured Image, 2-3 explanatory diagrams/infographics to insert in the text, and proper alt-text descriptions."
        else:
            instruction = "Suggest eye-catching media (images/GIFs) to accompany the post."

        return Task(
            description=f'Read the content and suggest a visual strategy for {platform}. {instruction}',
            expected_output='A visual plan/storyboard document.',
            agent=agent
        )
