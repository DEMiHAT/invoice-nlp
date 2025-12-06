import os
from dotenv import load_dotenv
from google.cloud import documentai_v1 as documentai

# Load .env file (VERY important)
load_dotenv(dotenv_path="./.env")

print("Project:", os.getenv("GCP_PROJECT_ID"))
print("Processor:", os.getenv("GCP_PROCESSOR_ID"))
print("Credentials:", os.getenv("GOOGLE_APPLICATION_CREDENTIALS"))

# Initialize client
client = documentai.DocumentProcessorServiceClient()
print("Client initialized successfully")
