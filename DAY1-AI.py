from google import genai

# Add your Gemini API key here
client = genai.Client(api_key="AIzaSyBKHt4bSkR6beXO2yhWWmcluVkHJTO5DOE")

response = client.models.generate_content(
    model="gemini-.5-flash",
    contents="Explain AI in simple words"
)

print(response.text)
