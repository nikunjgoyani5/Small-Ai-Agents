import streamlit as st
import openai
import logging
import json
from datetime import datetime
import re

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# OpenAI API key from environment variable
import os
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="📝 Blog Topic & Outline Generator",
    page_icon="📝",
    layout="wide"
)

def generate_blog_topics(keyword, industry, content_type, api_key):
    """Generate blog topic ideas using OpenAI GPT"""
    try:
        client = openai.OpenAI(api_key=api_key)
        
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
        return topics, None
        
    except Exception as e:
        logger.error("Error generating blog topics: %s", str(e))
        return None, str(e)

def generate_blog_outline(topic, keyword, industry, content_type, api_key):
    """Generate detailed blog outline using OpenAI GPT"""
    try:
        client = openai.OpenAI(api_key=api_key)
        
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
        return outline, None
        
    except Exception as e:
        logger.error("Error generating blog outline: %s", str(e))
        return None, str(e)

def generate_seo_analysis(keyword, industry, api_key):
    """Generate SEO analysis and suggestions using OpenAI GPT"""
    try:
        client = openai.OpenAI(api_key=api_key)
        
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
        return analysis, None
        
    except Exception as e:
        logger.error("Error generating SEO analysis: %s", str(e))
        return None, str(e)

def save_blog_plan(keyword, topics, outline, seo_analysis):
    """Save the blog plan to a file"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"blog_plan_{keyword.replace(' ', '_')}_{timestamp}.json"
        
        data = {
            "timestamp": datetime.now().isoformat(),
            "keyword": keyword,
            "topics": topics,
            "outline": outline,
            "seo_analysis": seo_analysis
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        return filename
    except Exception as e:
        logger.error("Error saving blog plan: %s", str(e))
        return None

def main():
    st.title("🚀 **Blog Topic & Outline Generator**")
    st.markdown("### **Transform your content creation with AI-powered strategy!** 🎯")
    
    # Add a motivational header
    st.markdown("""
    ---
    **🎉 Ready to dominate the content game?** 
    
    This AI tool will give you:
    - **5 Killer Blog Topics** that your audience will love
    - **Complete Content Outlines** that writers can follow
    - **SEO Analysis** that will boost your rankings
    
    Let's create some amazing content! 🚀
    ---
    """)
    
    # Sidebar configuration
    st.sidebar.header("⚙️ Configuration")
    
    # Industry selection
    industries = [
        "Technology", "Healthcare", "Finance", "Education", "Marketing", 
        "E-commerce", "Real Estate", "Travel", "Food & Beverage", "Fitness",
        "Fashion", "Automotive", "Legal", "Consulting", "Non-profit",
        "Entertainment", "Sports", "Science", "Environment", "Other"
    ]
    
    selected_industry = st.sidebar.selectbox(
        "Industry",
        industries,
        help="Select the industry your content targets"
    )
    
    # Content type selection
    content_types = [
        "How-to Guide", "Listicle", "Case Study", "Tutorial", "Comparison",
        "Review", "News/Update", "Opinion Piece", "Research Article", "Interview",
        "Infographic", "Video Script", "Podcast Script", "Social Media Post"
    ]
    
    selected_content_type = st.sidebar.selectbox(
        "Content Type",
        content_types,
        help="Choose the type of content you want to create"
    )
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("🎯 Input Parameters")
        
        # Keyword input
        keyword = st.text_input(
            "Target Keyword or Theme:",
            placeholder="e.g., digital marketing strategies, healthy recipes, tech trends",
            help="Enter the main keyword or theme for your blog content"
        )
        
        # Generate topics button
        st.markdown("---")
        st.markdown("### 🎯 **Step 1: Generate Your Blog Topics**")
        
        if st.button("🚀 **Generate 5 Killer Blog Topics!**", type="primary", disabled=not keyword.strip()):
            if keyword.strip():
                with st.spinner("Generating blog topic ideas..."):
                    topics, error = generate_blog_topics(keyword, selected_industry, selected_content_type, OPENAI_API_KEY)
                    
                    if topics:
                        st.session_state.topics = topics
                        st.session_state.keyword = keyword
                        st.session_state.industry = selected_industry
                        st.session_state.content_type = selected_content_type
                        st.success("Blog topics generated successfully!")
                    else:
                        st.error(f"Failed to generate topics: {error}")
            else:
                st.warning("Please enter a keyword first.")
        
        # Display generated topics
        if st.session_state.get('topics'):
            st.subheader("🎯 **Your AI-Generated Blog Topics**")
            
            # Parse and display topics in a more engaging format
            topics_text = st.session_state.topics
            st.markdown("---")
            
            # Create an expandable section for each topic
            topic_sections = topics_text.split('\n\n')
            for i, section in enumerate(topic_sections, 1):
                if section.strip():
                    with st.expander(f"🚀 **Topic {i}**", expanded=True):
                        st.markdown(section)
                        st.markdown("---")
            
            # Also show the raw text in a collapsible section
            with st.expander("📝 **View Raw Topics Text**"):
                st.text_area("Raw Topics:", value=topics_text, height=300, disabled=True)
            
            # Generate outline button
            st.markdown("---")
            st.markdown("### 📝 **Step 2: Create Your Content Outline**")
            
            if st.button("📝 **Generate Complete Blog Outline!**", type="secondary"):
                with st.spinner("Generating comprehensive blog outline..."):
                    outline, error = generate_blog_outline(
                        st.session_state.topics, 
                        st.session_state.keyword, 
                        st.session_state.industry, 
                        st.session_state.content_type, 
                        OPENAI_API_KEY
                    )
                    
                    if outline:
                        st.session_state.outline = outline
                        st.success("Blog outline generated successfully!")
                    else:
                        st.error(f"Failed to generate outline: {error}")
    
    with col2:
        st.header("📊 Generated Content")
        
        # Display blog outline
        if st.session_state.get('outline'):
            st.subheader("📋 **Your Complete Blog Outline**")
            
            outline_text = st.session_state.outline
            st.markdown("---")
            
            # Display outline in a more structured way
            st.markdown("### 🎯 **SEO & Meta Information**")
            st.info("This section contains your SEO title, meta description, and optimization tips")
            
            # Split outline into sections and display them nicely
            outline_sections = outline_text.split('\n\n')
            for i, section in enumerate(outline_sections, 1):
                if section.strip():
                    with st.expander(f"📝 **Section {i}**", expanded=True):
                        st.markdown(section)
                        st.markdown("---")
            
            # Also show the raw outline in a collapsible section
            with st.expander("📄 **View Raw Outline Text**"):
                st.text_area("Raw Outline:", value=outline_text, height=300, disabled=True)
            
            # Generate SEO analysis button
            st.markdown("---")
            st.markdown("### 🔍 **Step 3: Get Your SEO Strategy**")
            
            if st.button("🔍 **Generate SEO Analysis & Action Plan!**", type="secondary"):
                with st.spinner("Analyzing SEO opportunities..."):
                    seo_analysis, error = generate_seo_analysis(
                        st.session_state.keyword, 
                        st.session_state.industry, 
                        OPENAI_API_KEY
                    )
                    
                    if seo_analysis:
                        st.session_state.seo_analysis = seo_analysis
                        st.success("SEO analysis completed!")
                    else:
                        st.error(f"Failed to generate SEO analysis: {error}")
            
            # Display SEO analysis
            if st.session_state.get('seo_analysis'):
                st.subheader("🔍 **Your SEO Analysis & Action Plan**")
                
                seo_text = st.session_state.seo_analysis
                st.markdown("---")
                
                # Display SEO analysis in a more engaging format
                st.markdown("### 🎯 **Key SEO Insights**")
                st.success("Your AI has analyzed the competition and found opportunities!")
                
                # Split SEO analysis into sections and display them nicely
                seo_sections = seo_text.split('\n\n')
                for i, section in enumerate(seo_sections, 1):
                    if section.strip():
                        with st.expander(f"🔍 **SEO Insight {i}**", expanded=True):
                            st.markdown(section)
                            st.markdown("---")
                
                # Also show the raw SEO analysis in a collapsible section
                with st.expander("📊 **View Raw SEO Analysis**"):
                    st.text_area("Raw SEO Analysis:", value=seo_text, height=250, disabled=True)
                
                # Save and download options
                st.subheader("💾 **Save & Share Your Content Plan**")
                st.markdown("---")
                
                # Create a success message box
                st.success("🎉 **Congratulations!** You've generated a complete content strategy!")
                st.info("💡 **Pro Tip**: Save your plan to share with your team or refer back to later")
                
                # Save as JSON
                if st.button("📄 Save Complete Plan"):
                    filename = save_blog_plan(
                        st.session_state.keyword,
                        st.session_state.topics,
                        st.session_state.outline,
                        st.session_state.seo_analysis
                    )
                    if filename:
                        st.success(f"Complete blog plan saved to {filename}")
                        
                        # Download button
                        with open(filename, 'r', encoding='utf-8') as f:
                            st.download_button(
                                label="📥 Download JSON Plan",
                                data=f.read(),
                                file_name=filename,
                                mime="application/json"
                            )
                
                # Save as text
                if st.button("📝 Save as Text"):
                    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    text_content = f"""Blog Topic & Outline Generator
Generated on: {timestamp}
Keyword: {st.session_state.keyword}
Industry: {st.session_state.industry}
Content Type: {st.session_state.content_type}

{'='*60}
BLOG TOPICS
{'='*60}
{st.session_state.topics}

{'='*60}
DETAILED OUTLINE
{'='*60}
{st.session_state.outline}

{'='*60}
SEO ANALYSIS
{'='*60}
{st.session_state.seo_analysis}

---
Generated by Blog Topic & Outline Generator
"""
                    
                    st.download_button(
                        label="📥 Download Text Plan",
                        data=text_content,
                        file_name=f"blog_plan_{st.session_state.keyword.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )
        else:
            st.markdown("---")
            st.info("👆 **Ready to create amazing content?** Generate blog topics first to see the magic happen!")
            
            # Add some motivational content
            st.markdown("### 🚀 **What You'll Get:**")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("""
                **🎯 5 Blog Topics**
                - SEO-optimized titles
                - Target audience insights
                - Word count estimates
                - Difficulty levels
                """)
            
            with col2:
                st.markdown("""
                **📝 Detailed Outline**
                - Complete structure
                - H2/H3 headings
                - SEO tips
                - Meta descriptions
                """)
            
            with col3:
                st.markdown("""
                **🔍 SEO Analysis**
                - Keyword difficulty
                - Search volume
                - Competitor insights
                - Optimization tips
                """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    ### 🎉 **You're Ready to Create Amazing Content!**
    
    **🚀 Powered by OpenAI GPT-4** | **📝 Built with Streamlit** | **🎯 Perfect for marketers and content creators!**
    
    ---
    **💡 Pro Tips:**
    - Try different industry/content type combinations for fresh ideas
    - Use specific keywords for better results
    - Save your plans to build a content library
    - Share with your team for collaborative content creation
    
    **Ready to dominate the content game? Let's go! 🚀**
    """)

if __name__ == "__main__":
    main()
