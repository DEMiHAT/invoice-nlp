from google.cloud import documentai_v1 as documentai
from dotenv import load_dotenv
import os

load_dotenv("./.env")

client = documentai.DocumentProcessorServiceClient()

project_id = os.getenv("GCP_PROJECT_ID")
location = os.getenv("GCP_LOCATION")
processor_id = os.getenv("GCP_PROCESSOR_ID")

name = client.processor_path(project_id, location, processor_id)

file_path = "C:/Users/srira/OneDrive/Desktop/Unitive/Cloud vs Local OCR.pdf"


with open(file_path, "rb") as f:
    content = f.read()

document = {"content": content, "mime_type": "application/pdf"}

request = documentai.ProcessRequest(
    name=name,
    raw_document=document
)

result = client.process_document(request=request)

print("=== OCR TEXT (First 500 chars) ===")
print(result.document.text[:500])
