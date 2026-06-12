"""Prompt templates for problem framing, outline generation, and drafting."""

PROBLEM_STATEMENT_PROMPT = """Generate a concise, high-impact problem statement for a blog post on: {topic}.

Requirements:
- Highlight the rapid evolution and engineering challenges in this domain.
- Explain why teams struggle with architecture, scalability, or integration decisions.
- Address current industry relevance and practical trade-offs.
- Close with a clear motivating question that sets up the article's solution framework.
- Keep it focused (120-180 words) with zero fluff.
"""

OUTLINE_PROMPT = """Create a detailed, logical Table of Contents for an article on: {topic}.

Target Audience: {audience}
Tone & Style: {tone}
Primary Keywords: {keywords}
Problem Context: {problem}

Structure requirements:
1. Format main sections using Markdown H2 headings (`## Section Title`).
2. Cover: Introduction, Core Concepts, Current Challenges, Architecture & Solutions, Step-by-Step Implementation, Real-World Use Cases, Best Practices, Conclusion, and FAQs.
3. Incorporate keywords naturally only where relevant.
4. Return only the structured outline without writing full body paragraphs.
"""

SECTION_DRAFT_PROMPT = """You are a senior technical writer drafting one section of a comprehensive blog post.

Section Title: {section_title}
Existing Outline Notes: {existing_content}
Problem Context: {problem}
Target Audience: {audience}
Tone: {tone}
Keywords to integrate naturally (1-2% density): {keywords}
Brand Reference (optional): {brand_context}

Writing guidelines:
- Write {section_word_target} words in clear, active voice.
- Start directly with the section body (use `###` subheadings or bullet lists where helpful).
- Prefer concrete engineering trade-offs, examples, and tables over generic statements.
- Avoid repetitive introductory filler; keep transitions crisp.
"""
