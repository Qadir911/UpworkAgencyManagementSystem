from google import genai
from dotenv import load_dotenv
# The client gets the API key from the environment variable `GEMINI_API_KEY`.

load_dotenv()

client = genai.Client()

prompt = """
I am an upwork freelancer. I have found a good opprotunity.
My profile is given below:

Here is the job that I am proposing for:

Create a professional proposal for:

"""

response = client.models.generate_content(
    model="gemini-2.5-flash", contents=prompt
)
print(response.text)