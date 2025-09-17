
import os
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chat_models import init_chat_model

from app.config import OPENAI_API_KEY

class PDFService:
    def __init__(self):
        self.llm = init_chat_model(
            base_url="https://flow.ciandt.com/ai-orchestration-api/v1/openai",
            model="gpt-4o-mini",
            default_headers={"FlowAgent": "Flow Api"},
            api_key=OPENAI_API_KEY,
        )

    def process_pdf(self, file_content: bytes) -> str:
        # Save the bytes to a temporary file
        temp_file_path = "temp_pdf.pdf"
        with open(temp_file_path, "wb") as f:
            f.write(file_content)

        # Load PDF using langchain
        loader = PyPDFLoader(temp_file_path)
        documents = RecursiveCharacterTextSplitter(
            chunk_size=50, chunk_overlap=0, separators=["\n\n", "\n", " ", ""]
        ).split_documents(loader.load())

        # Extract text from PDF
        pdf_text = ""
        for doc in documents:
            pdf_text += doc.page_content + "\n"

        # Create prompt for conversion to markdown
        prompt = f"""Convert the following text to well-formatted markdown.
            Preserve all important formatting, headers, lists, and tables:\n\n 
            {pdf_text}"""
        
        response = self.llm.invoke(prompt)

        os.remove(temp_file_path)

        return response.text()
