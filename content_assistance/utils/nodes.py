from content_assistance.utils.states import BlogState
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
import re

load_dotenv()
from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-70b-8192")

def generate_problem(state:BlogState):
    system_prompt="""Generate a problem statement for a blog post about {topic}. The problem statement should:

    Highlight the rapid evolution and complexity of the field.
    Emphasize the challenges faced by businesses and developers in making informed decisions.
    Discuss the key factors that make the selection process difficult (e.g., performance, scalability, ease of use, support, integration).
    Address the relevance of the topic in 2025 and why it matters.
    End with a question or statement that sets up the need for a solution or evaluation framework.
    Ensure the problem statement is concise yet informative, presenting a clear challenge that the blog post will address.
    """
    topic = state.get("topic", "")
    system_message = system_prompt.format(topic=topic)
    response = llm.invoke([SystemMessage(content=system_message)])
    
    
    
    return {"problem":response.content}

def generate_frame(state:BlogState):
  
    system_prompt2=""" 
    TOPIC:{TOPIC}
    **Prompt:**  
    *"Generate a detailed and structured Table of Contents (ToC) for a comprehensive blog, whitepaper, or report on {TOPIC}.

    Audience: The content should be tailored for CEOs, CTOs, developers, startups, enterprise leaders, technical writers, product managers, etc.], ensuring relevance and clarity. Adjust complexity based on whether the audience consists of beginners, intermediate professionals, or advanced experts.

    ToC Structure: Ensure a logical flow, covering:

    Introduction

    Overview of TOPIC and its significance in INDUSTRY/USE CASE
    Current industry landscape and how AI is transforming this field
    Understanding the Core Concepts

    Fundamentals of TOPIC
    Comparison: Traditional vs. AI-driven approaches
    Key AI technologies and techniques (ML, NLP, Deep Learning, Federated Learning, etc.)
    Challenges in the Current System

    Major pain points in INSERT INDUSTRY/PROCESS
    Limitations of traditional methods
    How AI Solves These Challenges

    AI-driven improvements and innovations
    Technologies and methodologies used (e.g., predictive analytics, neural networks, automation)
    Real-world examples of AI applications in SPECIFIC INDUSTRY
    Key Benefits of AI Implementation

    Speed and efficiency improvements
    Cost reductions and resource optimization
    Increased accuracy and risk mitigation
    Predictive analytics and decision-making capabilities
    Enhanced security, compliance, and automation
    Step-by-Step Implementation Guide

    Step 1: Data Collection & Preparation
    Step 2: Model Selection & Training
    Step 3: AI Deployment & Integration
    Step 4: Real-Time Monitoring & Optimization
    Step 5: Security & Compliance Considerations
    Real-World Applications & Case Studies

    real-world examples of companies using AI in INDUSTRY
    How indusrty use 
    Future Trends & Advancements

    Emerging AI technologies in TOPIC
    Industry predictions and innovations
    Why Choose Amplework Softwate for AI Solutions?

    Expertise in TOPIC
    AI-driven solutions for TARGET INDUSTRY
    Case studies and success stories
    Conclusion 

    Summary of key takeaways
    Encouragement to adopt AI-driven solutions
    Next steps for businesses and professionals
    Frequently Asked Questions (FAQs)

    Common questions related to TOPIC
    Practical insights and actionable answers
    
    """
   
    system_prompt3=""" 
    TOPIC:{TOPIC}
    **Prompt:**  
    *"Generate a detailed and structured Table of Contents (ToC) for a comprehensive blog, whitepaper, or report on {TOPIC}.

    Audience: The content should be tailored for CEOs, CTOs, developers, startups, enterprise leaders, technical writers, product managers, etc.], ensuring relevance and clarity. Adjust complexity based on whether the audience consists of beginners, intermediate professionals, or advanced experts.

    ToC Structure: Ensure a logical flow, covering:

    Introduction
    Overview of TOPIC and its significance in INDUSTRY/USE CASE
    Current industry landscape and how AI is transforming this field
    Understanding the Core Concepts
    it must be 200-300 words.

    Fundamentals of TOPIC
    Comparison Traditional vs. AI-driven approaches
    Key AI technologies and techniques (ML, NLP, Deep Learning, Federated Learning, etc.)

    Challenges in the Current System
    Major pain points in INSERT INDUSTRY/PROCESS
    Limitations of traditional methods
    How AI Solves These Challenges

    AI-driven improvements and innovations
    Technologies and methodologies used (e.g., predictive analytics, neural networks, automation)
    Real-world examples of AI applications in SPECIFIC INDUSTRY

    Key Benefits of AI Implementation
    Speed and efficiency improvements
    Cost reductions and resource optimization
    Increased accuracy and risk mitigation
    Predictive analytics and decision-making capabilities
    Enhanced security, compliance, and automation

    Step-by-Step Implementation Guide
    explain implementation and logical flow 

    Real-World Applications
    real-world examples of companies using AI in INDUSTRY
    How indusrty use 

    Future Trends & Advancements
    Emerging AI technologies in TOPIC
    Industry predictions and innovations
    
    Why Choose Amplework Softwate for AI Solutions?
    Expertise in TOPIC
    AI-driven solutions for TARGET INDUSTRY
    cross-Linking Only include links to services and products.

    Conclusion 
    Summary of key takeaways
    Encouragement to adopt AI-driven solutions
    Next steps for businesses and professionals
    Don’t mention Amplework again in the conclusion.
    conclusion must be peragraph in 200 to 300 words.
    
    Frequently Asked Questions (FAQs)
    start directly with the questions and answers. Don’t add a paragraph.
    Common questions related to TOPIC
    Practical insights and actionable answers
    
    """
   
   
    topic = state.get("topic", "")
    problem = state.get("problem", "")
    system_message = system_prompt3.format(TOPIC=topic)
    response = llm.invoke([SystemMessage(content=system_message)]+[HumanMessage(content=topic)])
    
    
    
    return {"frame":response.content}

ample_info="""✅ **Company Information**

### **Company Name:** Amplework Software  
**Website:** [www.amplework.com](https://www.amplework.com)  

---

## **About Amplework Software**
Amplework Software is a premier AI Development Agency dedicated to empowering businesses through innovative and custom AI-driven solutions. As a leading AI solutions provider, Amplework specializes in designing and delivering bespoke AI technologies tailored precisely to meet specific business challenges across diverse industries.

Our expertise spans comprehensive AI services, including:
- AI/ML consulting
- AI automation
- AI model development and training
- Generative AI solutions
- Custom AI integration

Leveraging our deep technical proficiency and industry insights, we empower startups, SMBs, and enterprises to achieve seamless digital transformation and sustainable growth.

### **What Sets Us Apart**
We are committed to client success through:
- **Personalized AI strategies**
- **Meticulous execution**
- **Dedicated support**

At Amplework, we harness cutting-edge technology, foster innovation, and consistently deliver measurable results, positioning us as your trusted AI Development Partner.

### **Why Choose Amplework Software?**
- Tailored, advanced AI solutions
- Expertise in scalable AI integration
- End-to-end AI-driven digital transformation
- Dedicated, ongoing technical support

---

## **🎯 Our Mission and Vision**
**Mission:** To deliver innovative, reliable, and customized AI solutions that help businesses transform digitally, drive growth, and create measurable value.  
**Vision:** To be globally recognized as the most trusted and innovative AI Development Partner, consistently empowering businesses through intelligent technologies and strategic collaboration.

---

## **🌟 Our USPs**
- **Deep Technical Expertise:** Proven experience in the latest AI and machine learning technologies.
- **Custom AI Solutions:** Tailored solutions precisely designed for individual client needs.
- **Client-Centric Approach:** Transparent communication and dedicated collaboration.
- **End-to-End Support:** Comprehensive project management, deployment, and technical support.
- **Innovation-Driven:** Regularly updated methodologies leveraging cutting-edge AI technologies.

---

## **🚀 Why Trust Amplework for Your Next AI Project?**
Partnering with Amplework means working with an experienced, dedicated, and innovative AI team committed to your success. Here’s why:
- **Expert Team:** Highly skilled AI engineers and consultants specializing in the latest AI frameworks.
- **Customized Approach:** Tailored solutions designed for your unique business challenges.
- **Proven Track Record:** Successful delivery of multiple high-impact AI projects across industries.
- **Reliable Quality Assurance:** Rigorous testing, robust standards, and continuous optimization.
- **Transparent & Collaborative:** Open communication at every project phase, ensuring alignment and effectiveness.

---
"""


loader = TextLoader("./content_assistance/scr/data.txt")
documents = loader.load()
data=""
for doc in documents:
    data+=doc.page_content



def split_into_chunks(text):
    """
    Splits the given text into sections based on numbered headings.
    Returns a dictionary where keys are section titles and values are section content.
    """

    # Regular expression to detect section headings (e.g., "I. Introduction", "II. Overview...")
    pattern = r"(X{0,3}(IX|IV|V?I{0,3}))\.\s([^\n]+)"  # Matches Roman numerals followed by a title

    # Find all headings
    matches = re.findall(pattern, text)

    # Extract section titles
    headings = [f"{match[0]}. {match[2]}" for match in matches]  # Reconstruct full titles

    # Split the text based on the detected headings
    sections = re.split(pattern, text)[1:]  # Remove leading empty split

    # Create dictionary to store sections
    if headings:
        return {headings[i]: sections[i * 4 + 3].strip() for i in range(len(headings))}
    md_headings = re.findall(r"^##\s+(.+)$", text, flags=re.MULTILINE)
    return {h.strip(): "" for h in md_headings}

    return chunks

def generate_blog(state: BlogState):
    text = state.get("frame", "")
    keywords = state.get("keywords", "")
    problem = state.get("problem", "")
    chunks = split_into_chunks(text)


    blog_prompt3="""
        Keyword: {keywords}
        Problem: {problem}

        You are a professional technical content writer. Given the section title and an existing partial draft, generate high-quality, SEO-optimized content that is informative and engaging. The final output must be 200-250 words, written in active voice and structured for clarity.

        Section Title:
        {section_title}

        Existing Content (if any):
        {existing_content}

        Instructions:
        Audience & Tone:
        Tailor content for CEOs, CTOs, developers, startups, enterprise leaders, technical writers, and product managers.
        Adjust complexity based on audience expertise (beginner, intermediate, or advanced).
        Keep the tone technical, authoritative, and professional.
        Use tables to explain clearly wherever possible. 
        
        Content Structure & Guidelines:
        Introduction: Instead of discussing Amplework, introduce the key topics that will be covered it must be 200-300 words.
        Headings:
        Use H2 for main sections (e.g., Understanding Core Concepts, Challenges, etc.).
        Use subheadings and bullet points where necessary.
        Challenges & Solutions:
        Discuss challenges first, then offer solutions.
        Real-world examples of AI applications should be placed at the end, not under How to Solve These Challenges.
        Conclusion:
        Summarize key takeaways.
        Remove direct Call to Action wording.
        Additional Requirements:
        SEO Optimization: Maintain keyword density of 1-2% (primary & long-tail keywords).
        Cross-Linking: Only include links to Why Choose Amplework Software for AI Solutions?
        Content Style:
        Use active voice throughout .
        Keep content techical, concise, clear, and engaging.
        No case studies—only provide real-world examples.
        Ensure content flows logically and aligns with the section.
  
        
                """

    

    blog_content = ""

    for section, content in chunks.items():
        attempts = 0
        while attempts < 3:  # Guard against infinite regeneration loops
            attempts += 1
            system_message = blog_prompt3.format(
                section_title=section,
                existing_content=content,
                problem=problem,
                keywords=keywords
            )
            response = llm.invoke([SystemMessage(content=system_message)])
            generated_content = response.content
            
            # Ask for human validation
            user_feedback = state.get("human_check","")
            if user_feedback == "yes":
                blog_content += generated_content + "\n"
                break  # Move to the next chunk
            else:
                print(f"Regenerating content for section: {section} (attempt {attempts})...\n")
        else:
            blog_content += generated_content + "\n"

    return {"blog_info": blog_content}
def human_feedback(state: BlogState):
    """Pause for user feedback before proceeding."""
    print("\n⏸ Awaiting human feedback...")
    return state  # Ensure state is returned properly



def initiate_all_interviews(state: BlogState):
    """Conditional transition based on human feedback."""
    feedback = state.get("human_analyst_feedback", "").strip().lower()
    return "generate_bolg" if feedback == "approve" else "generate_frame"



