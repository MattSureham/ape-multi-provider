"""
Example usage of APE Multi-Provider Client
"""

import os
from src.ape_ai_client import KimiProvider, MinimaxProvider, GeminiProvider, APEAIClient

# Example 1: Use Kimi for paper generation
def generate_paper_kimi():
    """Generate economics paper using Kimi K2.5"""
    kimi = KimiProvider(
        api_key=os.getenv("KIMI_API_KEY"),
        model="kimi-k2.5"
    )
    
    system_prompt = """You are an expert economics researcher. 
Generate a rigorous academic paper on the given topic.
Include: Title, Abstract, Introduction, Methods, Results, Conclusion."""
    
    paper = kimi.generate(
        prompt="Minimum wage effects on employment in the retail sector",
        system=system_prompt,
        max_tokens=8192
    )
    
    print("Generated Paper:")
    print(paper[:500] + "...")
    return paper


# Example 2: Use Minimax for code review
def review_code_minimax():
    """Review Stata code using Minimax"""
    minimax = MinimaxProvider(
        api_key=os.getenv("MINIMAX_API_KEY"),
        group_id=os.getenv("MINIMAX_GROUP_ID"),
        model="abab6.5s-chat"
    )
    
    stata_code = """
    reg wage treatment post treatment_post, robust
    est store did
    outreg2 using results.doc, replace
    """
    
    review = minimax.generate(
        prompt=f"Review this Stata code for errors:\n\n{stata_code}",
        system="You are a senior research assistant specializing in econometrics code review.",
        max_tokens=2048
    )
    
    print("Code Review:")
    print(review)
    return review


# Example 3: Use Gemini for judging
def judge_papers_gemini():
    """Judge which paper is better using Gemini"""
    gemini = GeminiProvider(
        api_key=os.getenv("GEMINI_API_KEY"),
        model="gemini-1.5-flash"
    )
    
    paper1 = "Paper 1: Uses DiD with strong identification..."
    paper2 = "Paper 2: Uses RDD but sample size is small..."
    
    judgment = gemini.generate(
        prompt=f"Compare these papers and declare a winner:\n\n{paper1}\n\n{paper2}",
        system="You are a senior editor at QJE. Score on: identification, novelty, policy relevance.",
        max_tokens=2048
    )
    
    print("Judgment:")
    print(judgment)
    return judgment


# Example 4: APE-style workflow with fallback
def ape_workflow():
    """Full APE workflow with automatic fallback"""
    
    # Try Kimi first, fallback to Claude if fails
    kimi_config = {
        "api_type": "kimi",
        "api_key": os.getenv("KIMI_API_KEY"),
        "model": "kimi-k2.5"
    }
    
    fallback_config = {
        "api_type": "anthropic",
        "api_key": os.getenv("ANTHROPIC_API_KEY"),
        "model": "claude-3-5-sonnet-20241022"
    }
    
    client = APEAIClient(kimi_config)
    
    paper = client.generate_with_fallback(
        prompt="Generate a paper on universal basic income",
        system="You are an economics researcher.",
        fallback_config=fallback_config
    )
    
    print("Paper generated (with fallback if needed)")
    return paper


if __name__ == "__main__":
    print("APE Multi-Provider Examples")
    print("=" * 50)
    print("\n1. Generate paper with Kimi:")
    # generate_paper_kimi()
    
    print("\n2. Review code with Minimax:")
    # review_code_minimax()
    
    print("\n3. Judge papers with Gemini:")
    # judge_papers_gemini()
    
    print("\n4. Full APE workflow:")
    # ape_workflow()
    
    print("\nUncomment the function calls above to run examples.")
