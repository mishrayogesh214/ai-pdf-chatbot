import os
from dotenv import load_dotenv

from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.templating import Jinja2Templates

from PyPDF2 import PdfReader
from google import genai

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello"
)
print(response.text)
app = FastAPI()
templates = Jinja2Templates(directory="templates")
document_chunks = []

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.post("/upload")
async def upload_pdf(
    request: Request,
    file: UploadFile = File(...)
):

    global document_chunks

    filepath = f"uploads/{file.filename}"

    with open(filepath, "wb") as f:
        f.write(await file.read())

    # Read PDF
    reader = PdfReader(filepath)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    # Split into chunks
    document_chunks = text.split("\n")

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "message": "✅ PDF uploaded successfully!"
        }
    )


@app.post("/ask")
async def ask_question(
    request: Request,
    question: str = Form(...)
):

    global document_chunks

    if not document_chunks:

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "answer": "❌ Upload PDF first."
            }
        )

    # TF-IDF similarity
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        document_chunks + [question]
    )

    similarity = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )

    best_chunk_index = similarity.argmax()

    context_text = document_chunks[best_chunk_index]

    # Gemini AI response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
        PDF Context:
        {context_text}

        Question:
        {question}
        """
    )

    answer = response.text

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "answer": answer
        }
    )