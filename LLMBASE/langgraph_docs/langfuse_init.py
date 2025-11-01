import os

# Get keys for your project from the project settings page: https://cloud.langfuse.com
os.environ["LANGFUSE_PUBLIC_KEY"] = "pk-lf-0b3eb375-5315-4b0b-91ae-50914805fecc"
os.environ["LANGFUSE_SECRET_KEY"] = "sk-lf-31d55b84-6936-4c5e-9657-1bc0942c22df"
os.environ["LANGFUSE_BASE_URL"] = "http://localhost:3000"  # 🇪🇺 EU region
from langfuse import get_client

langfuse = get_client()

# Verify connection
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")

from langfuse.langchain import CallbackHandler

# Initialize Langfuse CallbackHandler for Langchain (tracing)
langfuse_handler = CallbackHandler()





