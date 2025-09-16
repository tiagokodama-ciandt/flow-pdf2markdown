
import os
from langchain.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.text_splitter import RecursiveCharacterTextSplitter


class PDFService:
    def __init__(self):
        self.llm = ChatOpenAI(
            base_url="https://flow.ciandt.com/ai-orchestration-api/v1/openai",
            model="gpt-4o-mini",
            default_headers={"FlowAgent": "Flow Api"},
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
            pdf_text += doc.page_content + "\n\n"

        # Create prompt for conversion to markdown
        prompt = PromptTemplate(
            input_variables=["text"],
            template="""Convert the following text to well-formatted markdown.
            Preserve all important formatting, headers, lists, and tables: 
            {text}"""
        )

        llm = self.llm
        chain = prompt | llm

        response = chain.invoke({"text": pdf_text})

        markdown = response.content

        os.remove(temp_file_path)

        return markdown
