import openai

def summarize_with_llm(content, provider):
    if provider == 'openai':
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": content}]
        )
        return response.choices[0].message['content']
    # Add functionality for Gemini here
