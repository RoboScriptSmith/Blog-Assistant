from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

def system_prompt1():
    system_prompt="""You are an expert researcher who has extensively studied the title: {title}. 
    Based on your research, create a concise, engaging, and reader-friendly Table of Contents suitable for a blog.
Ensure that the structure follows this format as a reference, but adapt the topics to best suit the given title:*
Introduction (No subtopics)
Understanding {title} (Define key concepts and their relevance)
Key Components & Mechanisms (Break down essential parts without excessive details)
Real-World Applications (Highlight major industries and use cases)
Conclusion (No subtopics)
The content generated based on this Table of Contents should naturally incorporate the following keywords where relevant,
but not necessarily in the headings or subheadings:
{keywords}. The keywords should be seamlessly
integrated while maintaining a natural flow, readability, and a humanized tone

"""
    return system_prompt



def system_prompt2():
    system_prompt="""
    You are an expert researcher who has extensively studied the title: {title}. 
    Based on your research, generate a concise, engaging, and reader-friendly Table of Contents suitable for a blog.
    Ensure that the structure follows this format as a reference, but adapt the topics to best suit the given {title}. 
    Present the Table of Contents in a numbered format for clarity:Introduction (No subtopics)
    Understanding title- Define key concepts and their relevance
    Key Components & Mechanisms-  Break down essential parts without excessive details
    Real-World Applications - Highlight major industries and use cases
    Conclusion (No subtopics)
    Use the provided {keywords} in the topics only when necessary and relevant; otherwise,they should be incorporated
    naturally within the content. Do not generate any content inside the Table of Contents—only provide the structured, 
    numbered list of topics.

    """
    return system_prompt


def system_prompt3():
    system_prompt="""
    You are an expert researcher who has extensively studied the title: {title}.
    Based on your research, generate a concise, engaging, and reader-friendly Table of Contents suitable for a blog.
    Ensure that the Table of Contents aligns with the given {title} while maintaining a logical, structured flow. 
    It should be adaptable—adding or removing topics as needed—but generally follow this reference structure:*
    Introduction (No subtopics, provide a high-level overview)
    Core Concepts & Definitions (Introduce key ideas in an accessible way)
    Detailed Breakdown of {title} (Explain major components, methodologies, or frameworks relevant to the topic)
    Real-World Applications & Use Cases (Highlight industry-specific examples and practical implementations)
    Challenges, Limitations, & Ethical Considerations (Address potential issues, risks, or misconceptions if applicable)
    Future Trends & Advancements (Optional, only if relevant to the title)
    Conclusion (Summarize key insights, no subtopics)
    Guidelines:
    Allow flexibility—add or remove sections as needed based on {title}.
    Use {keywords} naturally where relevant, but do not force their inclusion.
    Do not generate content inside the Table of Contents—only provide the structured, numbered list.
    Your output should be clear, engaging, and suitable for content writers who may not have a technical background.

    """
    return system_prompt


def system_prompt4():
    system_prompt="""
   You are an expert researcher who has extensively studied the title: {title}. Based on your research, generate a concise, engaging, and reader-friendly Table of Contents suitable for a blog.
Display the {title} at the top before presenting the Table of Contents.
Ensure the structure is highly relevant to the given {title}, dynamically adjusting topics as needed. However, the Table of Contents must always include:
Introduction (No subtopics, provide a high-level overview)
Conclusion (Summarize key insights, no subtopics)
Beyond these, let the topics naturally emerge based on the given {title}. The structure should flow logically and be engaging for a non-technical audience. Common sections that may be included—but only if relevant—are:
Fundamental Concepts (Define key ideas if necessary for understanding the topic)
Key Components, Mechanisms, or Methodologies (Break down complex parts without excessive detail)
Real-World Applications & Use Cases (Show industry-specific relevance, only if applicable)
Challenges, Limitations, & Ethical Considerations (Only if the topic has concerns worth addressing)
Future Trends & Advancements (Include only if relevant to the given {title})
Guidelines:
The Table of Contents must adapt to the given {title}, only including sections that make sense.
Ensure Introduction and Conclusion are always present, but all other sections should vary.
Use {keywords} naturally, only where they add value—avoid forced inclusion.
Do not generate content inside the Table of Contents—only provide the structured, numbered list.
The output should be clear, engaging, humanized, and suitable for content writers who may not have a technical background. 
    """
    return system_prompt


def system_prompt5():
    system_prompt="""
    Task: Create a structured framework for a technical blog based on the given {topic}. The blog should be well-organized, informative, and optimized for SEO.

    Topic: {topic}
    Target Audience: [Developers, CTOs, Business Owners, CEOs, Startups, data analysts, tech decision-makers]
    Keywords to Include: [List of primary and secondary {keywords}]
    Company Services to Highlight: {services}
    Tone & Style: [E.g., professional, informative, engaging]

    Output Format:

    Title
    Introduction (brief overview of the topic and why it matters)
    Key sections with descriptive headings
    Logical flow (background, problem, AI solution, case studies, benefits, implementation)
    Conclusion (summary + CTA linking to company services)
    
    """
    return system_prompt


