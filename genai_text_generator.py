"""
Simple Generative AI Text Generator (Prompt Based)
"""

def generate_text(prompt):
    responses = {
        "what is ai": "Artificial Intelligence is the simulation of human intelligence by machines.",
        "what is machine learning": "Machine Learning is a subset of AI that learns from data.",
        "what is generative ai": "Generative AI creates new content such as text, images, or code.",
        "what is nlp": "Natural Language Processing helps machines understand human language."
    }

    prompt = prompt.lower()
    return responses.get(
        prompt,
        "This is a sample AI-generated response based on your input prompt."
    )


if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")
    output = generate_text(user_prompt)
    print("\nAI Response:")
    print(output)
