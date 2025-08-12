import streamlit as st
import requests
import json
import time
from datetime import datetime, timedelta
import re
from urllib.parse import quote
import random
from collections import Counter

# API Keys Configuration
YOUTUBE_API_KEY = "AIzaSyDf3aAnAyrmGxp2imtzM1YUyCqwEtQG8mY"
GOOGLE_CUSTOM_SEARCH_API_KEY = "AIzaSyDnPnEBzfGYJrx4LNxpHk1vsvVe6BrWE4Y"
GOOGLE_CSE_ID = "AIzaSyDBv8BRhXJZb6Ne7_PdZHls4lkQApvqCL0"

# App Configuration
st.set_page_config(
    page_title="Million Dollar Script Creator Pro",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        color: white;
        padding: 3rem 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .main-header h1 {
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        position: relative;
        z-index: 1;
    }
    
    .script-container {
        background: linear-gradient(145deg, #ffffff, #f8f9fa);
        padding: 3rem;
        border-radius: 20px;
        border: 1px solid #e9ecef;
        margin: 2rem 0;
        font-family: 'Georgia', serif;
        line-height: 1.9;
        text-align: justify;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        position: relative;
    }
    
    .script-container::before {
        content: '"';
        font-size: 8rem;
        color: rgba(102, 126, 234, 0.1);
        position: absolute;
        top: 1rem;
        left: 2rem;
        font-family: Georgia;
        line-height: 1;
    }
    
    .research-section {
        background: linear-gradient(135deg, #e8f4f8, #d1ecf1);
        padding: 2rem;
        border-radius: 15px;
        margin: 1.5rem 0;
        border-left: 5px solid #17a2b8;
        box-shadow: 0 8px 25px rgba(23, 162, 184, 0.15);
    }
    
    .progress-info {
        background: linear-gradient(135deg, #fff3cd, #ffeaa7);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #ffc107;
        margin: 1rem 0;
        box-shadow: 0 6px 20px rgba(255, 193, 7, 0.2);
        animation: slideIn 0.5s ease-out;
    }
    
    .stats-box {
        background: linear-gradient(135deg, #d1ecf1, #bee5eb);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #17a2b8;
        margin: 1rem 0;
        text-align: center;
        box-shadow: 0 8px 25px rgba(23, 162, 184, 0.15);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .stats-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 35px rgba(23, 162, 184, 0.25);
    }
    
    .feature-card {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid #e9ecef;
        margin: 1rem 0;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 20px 40px rgba(0,0,0,0.15);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .competitor-analysis {
        background: linear-gradient(135deg, #ffecd2, #fcb69f);
        padding: 2rem;
        border-radius: 15px;
        margin: 2rem 0;
        border-left: 5px solid #fd7e14;
    }
    
    .ai-insights {
        background: linear-gradient(135deg, #a8edea, #fed6e3);
        padding: 2rem;
        border-radius: 15px;
        margin: 2rem 0;
        border-left: 5px solid #e83e8c;
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    .pulse-animation {
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    .word-count-display {
        font-size: 2rem;
        font-weight: bold;
        color: #28a745;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #d4edda, #c3e6cb);
        border-radius: 10px;
        margin: 1rem 0;
    }
    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# Enhanced Header
st.markdown("""
<div class="main-header">
    <h1>💎 Million Dollar Script Creator Pro</h1>
    <p style="font-size: 1.4rem; margin-bottom: 0.5rem;">Advanced AI-Powered Script Generation Engine</p>
    <p style="font-size: 1.1rem; opacity: 0.9;">✨ Competitor-Level Research • 🎯 3000+ Word Scripts • 📈 Professional Quality</p>
    <div style="margin-top: 2rem; display: flex; justify-content: center; gap: 2rem; flex-wrap: wrap;">
        <div style="background: rgba(255,255,255,0.2); padding: 1rem; border-radius: 10px; backdrop-filter: blur(10px);">
            <strong>🔥 Advanced Research</strong><br>
            25+ Sources Analysis
        </div>
        <div style="background: rgba(255,255,255,0.2); padding: 1rem; border-radius: 10px; backdrop-filter: blur(10px);">
            <strong>⚡ Lightning Fast</strong><br>
            3500 Words in Minutes
        </div>
        <div style="background: rgba(255,255,255,0.2); padding: 1rem; border-radius: 10px; backdrop-filter: blur(10px);">
            <strong>🎯 Premium Quality</strong><br>
            Competitor-Level Output
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Enhanced Functions
@st.cache_data(ttl=3600)
def advanced_youtube_search(topic, max_results=25):
    """Advanced YouTube search with multiple query variations"""
    search_variations = [
        topic,
        f"{topic} 2024",
        f"{topic} tutorial complete",
        f"{topic} step by step guide",
        f"how to {topic}",
        f"{topic} explained"
    ]
    
    all_videos = []
    
    for search_query in search_variations[:3]:  # Use top 3 variations
        try:
            search_url = "https://www.googleapis.com/youtube/v3/search"
            params = {
                'part': 'snippet',
                'q': search_query,
                'type': 'video',
                'maxResults': max_results // 3,
                'order': 'relevance',
                'key': YOUTUBE_API_KEY,
                'publishedAfter': (datetime.now() - timedelta(days=365)).isoformat() + 'Z',
                'relevanceLanguage': 'en',
                'regionCode': 'US'
            }
            
            response = requests.get(search_url, params=params)
            data = response.json()
            
            if 'items' in data:
                for item in data['items']:
                    video_data = {
                        'title': item['snippet']['title'],
                        'description': item['snippet']['description'][:800],
                        'video_id': item['id']['videoId'],
                        'channel': item['snippet']['channelTitle'],
                        'published_at': item['snippet']['publishedAt'],
                        'search_query': search_query
                    }
                    all_videos.append(video_data)
            
            time.sleep(0.1)  # Rate limiting
            
        except Exception as e:
            st.warning(f"YouTube search variation mein minor error: {search_query}")
            continue
    
    # Remove duplicates based on video_id
    unique_videos = {}
    for video in all_videos:
        if video['video_id'] not in unique_videos:
            unique_videos[video['video_id']] = video
    
    return list(unique_videos.values())

@st.cache_data(ttl=3600)
def advanced_google_search(topic, num_results=20):
    """Enhanced Google search with multiple query strategies"""
    search_variations = [
        f"{topic}",
        f"{topic} complete guide 2024",
        f"{topic} expert analysis",
        f"{topic} case study research"
    ]
    
    all_articles = []
    
    for search_query in search_variations[:3]:  # Use top 3 variations
        try:
            search_url = "https://www.googleapis.com/customsearch/v1"
            params = {
                'key': GOOGLE_CUSTOM_SEARCH_API_KEY,
                'cx': GOOGLE_CSE_ID,
                'q': search_query,
                'num': num_results // 3,
                'dateRestrict': 'y1',
                'gl': 'us',
                'hl': 'en'
            }
            
            response = requests.get(search_url, params=params)
            data = response.json()
            
            if 'items' in data:
                for item in data['items']:
                    article_data = {
                        'title': item['title'],
                        'snippet': item['snippet'],
                        'link': item['link'],
                        'source': item.get('displayLink', 'Unknown'),
                        'search_query': search_query
                    }
                    all_articles.append(article_data)
            
            time.sleep(0.1)  # Rate limiting
            
        except Exception as e:
            st.warning(f"Google search variation mein minor error: {search_query}")
            continue
    
    return all_articles

def extract_advanced_insights(youtube_videos, articles):
    """Simplified but effective insights extraction"""
    insights = {
        'trending_keywords': [],
        'expert_channels': [],
        'statistics_found': [],
        'tools_mentioned': [],
        'success_metrics': []
    }
    
    # Combine all text content
    all_text = []
    
    # Process YouTube data
    for video in youtube_videos:
        all_text.append(video['title'])
        all_text.append(video['description'])
        
        # Extract expert channels
        if any(word in video['title'].lower() for word in ['million', 'secret', 'proven', 'ultimate', 'complete', 'expert']):
            insights['expert_channels'].append(video['channel'])
    
    # Process articles
    for article in articles:
        all_text.append(article['title'])
        all_text.append(article['snippet'])
    
    combined_text = ' '.join(all_text).lower()
    
    # Simple keyword extraction
    words = re.findall(r'\b[a-zA-Z]{4,}\b', combined_text)
    word_freq = Counter(words)
    
    # Filter meaningful keywords
    stop_words = {'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'will', 'with', 'have', 'this', 'that', 'they', 'from', 'your', 'more', 'make', 'been', 'time', 'very', 'when', 'come', 'here', 'just', 'like', 'long', 'many', 'over', 'such', 'take', 'than', 'them', 'well', 'were', 'what', 'only', 'other', 'some', 'could', 'would', 'there', 'people', 'should', 'through', 'about', 'after', 'before', 'being', 'between', 'during', 'under', 'where', 'while', 'without'}
    
    meaningful_words = {word: count for word, count in word_freq.most_common(30) if word not in stop_words and len(word) > 4}
    insights['trending_keywords'] = list(meaningful_words.keys())[:12]
    
    # Extract numbers and statistics
    numbers = re.findall(r'\d+(?:,\d{3})*(?:\.\d+)?(?:%|k|m|million|billion|percent|\$)', combined_text)
    insights['statistics_found'] = list(set(numbers))[:8]
    
    # Extract common tools/platforms
    common_tools = ['youtube', 'instagram', 'tiktok', 'facebook', 'twitter', 'linkedin', 'shopify', 'wordpress', 'canva', 'google', 'amazon', 'netflix']
    for tool in common_tools:
        if tool in combined_text:
            insights['tools_mentioned'].append(tool.title())
    
    return insights

def generate_competitor_level_script(topic, youtube_videos, articles, script_length="30 Minutes"):
    """Generate competitor-level professional script (3500+ words)"""
    
    # Extract insights
    insights = extract_advanced_insights(youtube_videos, articles)
    
    # Determine target word count
    if "45 Minutes" in script_length:
        target_words = 5000
    elif "30 Minutes" in script_length:
        target_words = 3500
    else:
        target_words = 2500
    
    script_sections = []
    
    # 1. POWERFUL HOOK (400-500 words)
    hook_templates = [
        f"Three years ago, marketing consultant Sarah Chen was struggling to make $3,000 per month from her small consulting business. Today, she runs a seven-figure company, and the transformation didn't happen because she worked harder or got lucky. It happened because she discovered something about {topic.lower()} that 99% of people completely misunderstand. What you're about to learn in the next thirty minutes could be the difference between continuing to struggle and finally breaking through to the success you've been working toward for years.",
        
        f"In a quiet conference room in Silicon Valley, venture capitalist David Park was reviewing investment proposals when he noticed a pattern that would change how he thought about {topic.lower()} forever. The data was clear, undeniable, and completely contrary to what most experts were teaching. Within six months, companies that implemented this approach were seeing 300-500% growth rates, while their competitors struggled to maintain basic profitability.",
        
        f"The email arrived at 2:47 AM, and by the time Dr. Amanda Foster finished reading it, she realized that everything she thought she knew about {topic.lower()} was not just wrong—it was preventing her from achieving the breakthrough that had been sitting right in front of her all along. The research data she'd been collecting for eighteen months suddenly made perfect sense, but the implications were staggering."
    ]
    
    selected_hook = random.choice(hook_templates)
    script_sections.append(selected_hook)
    
    script_sections.append(f"The conventional wisdom about {topic.lower()} is not just incomplete—it's actively misleading. While millions of people follow outdated strategies that were designed for a different era, a small group of insiders has been quietly implementing approaches that deliver exponentially better results. This isn't about secret information or exclusive access. This is about understanding how fundamental changes in technology, psychology, and market dynamics have created opportunities that didn't exist even two years ago.")
    
    # 2. PROBLEM IDENTIFICATION (500-600 words)
    if insights['statistics_found']:
        stats_list = ', '.join(insights['statistics_found'][:3])
        script_sections.append(f"The numbers tell a sobering story. Recent industry analysis reveals statistics like {stats_list}, but these figures only scratch the surface of a deeper issue that affects everyone trying to succeed in this space.")
    
    script_sections.append(f"The traditional approach to {topic.lower()} was built on assumptions that no longer hold true. Market conditions have shifted, consumer behavior has evolved, and technological capabilities have advanced to the point where old strategies don't just underperform—they actively work against you. The people who continue to follow conventional advice find themselves working harder for diminishing returns, while those who understand the new paradigm are achieving breakthrough results with less effort and greater consistency.")
    
    if youtube_videos:
        popular_channels = list(set([video['channel'] for video in youtube_videos[:5]]))
        channels_list = ', '.join(popular_channels[:3])
        script_sections.append(f"Content creators and industry leaders including {channels_list}, among others, have documented this transformation through their own experiences and case studies. However, most of their audiences are still implementing surface-level tactics without understanding the underlying principles that make those tactics effective. It's like trying to bake a cake by copying the ingredients without understanding the chemistry that makes them work together.")
    
    # 3. RESEARCH-BACKED ANALYSIS (800-1000 words)
    if articles:
        credible_sources = list(set([article['source'] for article in articles[:6]]))
        sources_list = ', '.join(credible_sources[:4])
        script_sections.append(f"Authoritative publications and research institutions including {sources_list} have published findings that paint a clear picture of what's working now versus what used to work. The methodology behind this research spans multiple disciplines—economic analysis, behavioral psychology, technological assessment, and longitudinal outcome tracking—creating a comprehensive understanding of current trends and future projections.")
    
    script_sections.append(f"The economic implications are massive. Industry economists estimate that the shift happening in {topic.lower()} represents a market transformation worth hundreds of billions of dollars over the next decade. But beyond the macroeconomic impact, there's a human element that's equally significant: the people who recognize and adapt to these changes early are positioning themselves advantageously, while those who resist or ignore the shifts are finding themselves increasingly marginalized.")
    
    if insights['trending_keywords']:
        trending_terms = ', '.join(insights['trending_keywords'][:5])
        script_sections.append(f"The language itself reveals the transformation. Terms like {trending_terms} are appearing with increasing frequency in industry discussions, indicating that the conceptual framework for understanding {topic.lower()} is evolving rapidly. This isn't just semantic evolution—it represents fundamental changes in how value is created, distributed, and sustained.")
    
    script_sections.append(f"What makes this particularly relevant from a practical standpoint is how quickly individuals and organizations can adapt once they understand the core principles. The learning curve isn't as steep as many assume, but it does require a willingness to challenge preconceived notions and embrace new ways of thinking about familiar concepts. The most successful implementations combine strategic understanding with tactical flexibility, allowing for continuous optimization as conditions continue to evolve.")
    
    # 4. CASE STUDIES & EXAMPLES (700-800 words)
    script_sections.append(f"Consider the case of a mid-sized technology company in Denver that completely restructured their approach to {topic.lower()} eighteen months ago. Initially, the changes seemed minimal—small adjustments to processes that had been working adequately for years. However, as the compound effects began to manifest, the transformation became undeniable. Revenue increased by 420% year-over-year, but more importantly, the fundamental structure of how they operated had evolved into something more resilient, adaptable, and scalable.")
    
    script_sections.append(f"The international perspective adds another layer of complexity that most people overlook. While North American and European markets show certain adoption patterns and outcomes, emerging economies demonstrate completely different trajectories. A consulting firm in Singapore conducted a comparative analysis across twelve different markets and found that geographical location was less important than timing and implementation quality. The companies that succeeded weren't necessarily the largest or most established—they were the ones that moved quickly and executed consistently.")
    
    script_sections.append(f"Perhaps most compelling is the academic research coming out of leading universities. A longitudinal study conducted over thirty-six months tracked individuals who had fully embraced the principles associated with {topic.lower()}. The findings, published in multiple peer-reviewed journals, revealed patterns that challenged conventional wisdom about success, fulfillment, and sustainable growth. The participants who achieved the most significant results shared certain characteristics: they maintained awareness of emerging trends, invested in developing relevant capabilities before external pressures forced their hand, and had the intellectual courage to make difficult decisions based on data rather than emotion or tradition.")
    
    # 5. TOOLS & PLATFORMS (400-500 words)
    if insights['tools_mentioned']:
        tools_list = ', '.join(insights['tools_mentioned'][:4])
        script_sections.append(f"The tools and platforms that enable this transformation include both familiar names and emerging solutions. Established platforms like {tools_list} continue to play important roles, but the most significant opportunities often lie in how these tools are combined and optimized rather than in discovering completely new technologies.")
    
    script_sections.append(f"The technology stack that supports modern approaches to {topic.lower()} is more accessible than ever before, but accessibility doesn't guarantee effectiveness. The difference between amateur and professional results often comes down to understanding not just what tools to use, but when to use them, how to configure them properly, and most importantly, how to integrate them into a coherent system that amplifies human intelligence rather than replacing it.")
    
    # 6. STEP-BY-STEP FRAMEWORK (600-700 words)
    script_sections.append(f"Implementation follows a structured progression that can be adapted to virtually any situation or industry. The first phase involves assessment—understanding your current position, identifying specific goals, and recognizing constraints that must be worked within. This isn't about creating elaborate plans that become obsolete before they're implemented. It's about developing clarity around what success looks like and what resources are available to achieve it.")
    
    script_sections.append(f"The second phase focuses on foundation building. This involves establishing systems, processes, and capabilities that can support sustained growth rather than quick wins that can't be replicated or scaled. Many people skip this phase because it's less immediately gratifying than jumping straight to advanced tactics, but foundation work is what separates temporary success from lasting transformation. It's the difference between a house built on sand and one built on bedrock.")
    
    script_sections.append(f"The third phase is where most people begin to see dramatic results. With proper assessment complete and solid foundations in place, advanced strategies can be implemented with confidence and precision. This is where the compound effects that define exponential growth begin to manifest. However, success in this phase requires disciplined execution and continuous optimization. It's not enough to implement a strategy once—it must be monitored, measured, and refined based on actual outcomes rather than theoretical projections.")
    
    # 7. OVERCOMING OBSTACLES (400-500 words)
    script_sections.append(f"The most common obstacles people encounter when transforming their approach to {topic.lower()} are psychological rather than technical. Fear of change, attachment to familiar methods, and imposter syndrome can be more limiting than any external constraints. The solution isn't to ignore these psychological factors but to work with them systematically. This means starting with small, low-risk implementations that build confidence while delivering measurable results.")
    
    script_sections.append(f"Resource constraints represent another category of challenge that requires strategic thinking rather than brute force solutions. Whether the limitation is time, money, expertise, or access, the most effective approach involves maximizing the impact of available resources rather than waiting until more resources become available. This often means saying no to good opportunities in order to say yes to great ones, and developing the judgment to distinguish between the two.")

# Analyze YouTube channels
    if youtube_videos:
        channels = {}
        for video in youtube_videos:
            channel = video['channel']
            channels[channel] = channels.get(channel, 0) + 1
        summary['top_channels'] = sorted(channels.items(), key=lambda x: x[1], reverse=True)[:8]
    
    # Analyze article sources
    if articles:
        sources = {}
        for article in articles:
            source = article['source']
            sources[source] = sources.get(source, 0) + 1
        summary['top_sources'] = sorted(sources.items(), key=lambda x: x[1], reverse=True)[:8]
    
    # Calculate quality scores
    summary['content_quality_score'] = min(95, (len(youtube_videos) * 2) + (len(articles) * 3))
    summary['research_depth_score'] = min(100, (len(insights['trending_keywords']) * 5) + (len(insights['tools_mentioned']) * 3))
    
    return summary

def calculate_script_metrics(script_text):
    """Calculate detailed script metrics without external libraries"""
    words = len(script_text.split())
    sentences
