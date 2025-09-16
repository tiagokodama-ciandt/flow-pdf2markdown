# PDF to Markdown Converter

## How to Run

1. Create a virtual environment:

python -m venv venv source venv/bin/activate # On Windows: venv\Scripts\activate


2. Install requirements:
pip install -r requirements.txt


3. Set your OpenAI API key in the `.env` file:
OPENAI_API_KEY=your_api_key_here


4. Run the application:
uvicorn app.main:app --reload


5. Access the API at http://localhost:8000
- API documentation available at http://localhost:8000/docs

## To use the application:

Send a POST request to /api/convert-pdf with a PDF file in the request body
The API will respond with a JSON object containing the markdown conversion of the PDF
The application uses:

FastAPI for the REST API
LangChain with OpenAI for PDF processing and markdown conversion
PyPDF for PDF document loading
Environmental variables for configuration