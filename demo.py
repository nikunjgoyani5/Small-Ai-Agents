#!/usr/bin/env python3
"""
Demo script for the Blog Topic & Outline Generator
This script demonstrates how to use the core functionality without the Streamlit interface.
"""

import openai
import logging
import json
from datetime import datetime

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# OpenAI API key from environment variable
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def generate_blog_topics(keyword, industry, content_type):
    """Generate blog topic ideas using OpenAI GPT"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        system_prompt = f"""You are an expert content strategist and SEO specialist. Generate 5 compelling blog topic ideas based on the keyword and industry provided.

Industry: {industry}
Content Type: {content_type}
Keyword/Theme: {keyword}

Generate topics that are:
1. SEO-optimized with the target keyword
2. Engaging and click-worthy
3. Relevant to the target audience
4. Different angles/approaches to the same topic
5. Include estimated word count and difficulty level

Format each topic as:
- Title: [SEO-optimized title]
- Target Audience: [Who would read this]
- Word Count: [Estimated length]
- Difficulty: [Beginner/Intermediate/Advanced]
- Key Points: [3-4 main points to cover]"""

        user_prompt = f"Generate 5 blog topic ideas for keyword: {keyword}"

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.8,
            max_tokens=1500
        )
        
        topics = response.choices[0].message.content.strip()
        logger.info("Successfully generated blog topics for keyword: %s", keyword)
        return topics
        
    except Exception as e:
        logger.error("Error generating blog topics: %s", str(e))
        return None

def generate_blog_outline(topic, keyword, industry, content_type):
    """Generate detailed blog outline using OpenAI GPT"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        system_prompt = f"""You are an expert content strategist and blog writer. Create a comprehensive, SEO-optimized blog outline for the given topic.

Topic: {topic}
Keyword: {keyword}
Industry: {industry}
Content Type: {content_type}

Create a detailed outline that includes:
1. SEO-optimized title with the target keyword
2. Meta description (150-160 characters)
3. Introduction section with hook
4. Main content sections with H2 headings
5. Sub-sections with H3 headings
6. Key takeaways/conclusion
7. Suggested internal/external links
8. Estimated word count for each section
9. SEO tips and keyword placement suggestions

Format as a structured outline with clear hierarchy."""

        user_prompt = f"Generate a detailed blog outline for: {topic}"

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        outline = response.choices[0].message.content.strip()
        logger.info("Successfully generated blog outline for topic: %s", topic)
        return outline
        
    except Exception as e:
        logger.error("Error generating blog outline: %s", str(e))
        return None

def generate_seo_analysis(keyword, industry):
    """Generate SEO analysis and suggestions using OpenAI GPT"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        system_prompt = f"""You are an SEO expert. Provide comprehensive SEO analysis and recommendations for the given keyword and industry.

Keyword: {keyword}
Industry: {industry}

Provide analysis including:
1. Keyword Difficulty Assessment
2. Search Volume Estimation
3. Related Keywords and Long-tail Variations
4. Content Gap Opportunities
5. Competitor Analysis Insights
6. SEO Best Practices for This Industry
7. Content Strategy Recommendations
8. Technical SEO Considerations
9. Local SEO Opportunities (if applicable)
10. Featured Snippet Optimization Tips

Format as clear, actionable recommendations."""

        user_prompt = f"Provide SEO analysis for keyword: {keyword}"

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.6,
            max_tokens=1500
        )
        
        analysis = response.choices[0].message.content.strip()
        logger.info("Successfully generated SEO analysis for keyword: %s", keyword)
        return analysis
        
    except Exception as e:
        logger.error("Error generating SEO analysis: %s", str(e))
        return None

def save_blog_plan(keyword, topics, outline, seo_analysis):
    """Save the blog plan to a file"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"blog_plan_{keyword.replace(' ', '_')}_{timestamp}.txt"
        
        content = f"""Blog Topic & Outline Generator
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Keyword: {keyword}

{'='*60}
BLOG TOPICS
{'='*60}
{topics}

{'='*60}
DETAILED OUTLINE
{'='*60}
{outline}

{'='*60}
SEO ANALYSIS
{'='*60}
{seo_analysis}

---
Generated by Blog Topic & Outline Generator Demo
"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        
        logger.info("Blog plan saved to %s", filename)
        return filename
    except Exception as e:
        logger.error("Error saving blog plan: %s", str(e))
        return None

def main():
    """Main demo function"""
    print("📝 Blog Topic & Outline Generator Demo")
    print("=" * 60)
    
    # Sample configurations for demonstration
    sample_configs = [
        {
            "title": "Digital Marketing Strategy",
            "keyword": "digital marketing strategies",
            "industry": "Marketing",
            "content_type": "How-to Guide"
        },
        {
            "title": "Healthy Recipe Ideas",
            "keyword": "healthy recipes",
            "industry": "Food & Beverage",
            "content_type": "Listicle"
        },
        {
            "title": "Tech Industry Trends",
            "keyword": "tech trends 2024",
            "industry": "Technology",
            "content_type": "Research Article"
        }
    ]
    
    print("\n📝 Sample Configurations Available:")
    for i, config in enumerate(sample_configs, 1):
        print(f"\n{i}. {config['title']}")
        print(f"   Keyword: {config['keyword']}")
        print(f"   Industry: {config['industry']}")
        print(f"   Content Type: {config['content_type']}")
    
    # Get user selection
    print("\n📝 Choose a sample configuration (1-3) or create your own:")
    choice = input("Choice: ").strip()
    
    if choice in ['1', '2', '3']:
        selected_config = sample_configs[int(choice) - 1]
        keyword = selected_config['keyword']
        industry = selected_config['industry']
        content_type = selected_config['content_type']
        print(f"\n✅ Selected: {selected_config['title']}")
    else:
        print("\n📝 Enter your configuration:")
        keyword = input("Keyword/Theme: ").strip()
        if not keyword:
            print("❌ No keyword provided. Exiting.")
            return
        
        print("\n🏭 Available industries:")
        industries = ["Technology", "Healthcare", "Finance", "Education", "Marketing", "E-commerce", "Real Estate", "Travel", "Food & Beverage", "Fitness", "Fashion", "Automotive", "Legal", "Consulting", "Non-profit", "Entertainment", "Sports", "Science", "Environment", "Other"]
        for i, ind in enumerate(industries, 1):
            print(f"   {i:2d}. {ind}")
        
        industry_choice = input("\nSelect industry (1-20): ").strip()
        try:
            industry = industries[int(industry_choice) - 1]
        except:
            industry = "Other"
        
        print("\n📊 Available content types:")
        content_types = ["How-to Guide", "Listicle", "Case Study", "Tutorial", "Comparison", "Review", "News/Update", "Opinion Piece", "Research Article", "Interview", "Infographic", "Video Script", "Podcast Script", "Social Media Post"]
        for i, ct in enumerate(content_types, 1):
            print(f"   {i:2d}. {ct}")
        
        content_choice = input("\nSelect content type (1-14): ").strip()
        try:
            content_type = content_types[int(content_choice) - 1]
        except:
            content_type = "How-to Guide"
    
    # Display configuration
    print(f"\n🎯 Configuration:")
    print(f"   Keyword: {keyword}")
    print(f"   Industry: {industry}")
    print(f"   Content Type: {content_type}")
    
    # Generate blog topics
    print(f"\n🚀 Generating blog topics...")
    topics = generate_blog_topics(keyword, industry, content_type)
    
    if not topics:
        print("❌ Failed to generate blog topics.")
        return
    
    # Display topics
    print("\n" + "=" * 60)
    print("📋 GENERATED BLOG TOPICS")
    print("=" * 60)
    print(topics)
    
    # Generate blog outline
    print(f"\n📝 Generating detailed blog outline...")
    outline = generate_blog_outline(topics, keyword, industry, content_type)
    
    if not outline:
        print("❌ Failed to generate blog outline.")
        return
    
    # Display outline
    print("\n" + "=" * 60)
    print("📝 DETAILED BLOG OUTLINE")
    print("=" * 60)
    print(outline)
    
    # Generate SEO analysis
    print(f"\n🔍 Generating SEO analysis...")
    seo_analysis = generate_seo_analysis(keyword, industry)
    
    if not seo_analysis:
        print("❌ Failed to generate SEO analysis.")
        return
    
    # Display SEO analysis
    print("\n" + "=" * 60)
    print("🔍 SEO ANALYSIS & RECOMMENDATIONS")
    print("=" * 60)
    print(seo_analysis)
    
    # Save results
    print(f"\n💾 Saving complete blog plan...")
    filename = save_blog_plan(keyword, topics, outline, seo_analysis)
    
    if filename:
        print(f"✅ Complete blog plan saved to '{filename}'")
    else:
        print("❌ Failed to save blog plan")
    
    print("\n🎉 Demo completed successfully!")
    print("\n💡 Tips:")
    print("   - Use the web interface for better formatting")
    print("   - Try different industry/content type combinations")
    print("   - Use specific keywords for better results")
    print("   - Save plans for future reference")
    print("   - Export to share with team members")

if __name__ == "__main__":
    main()
