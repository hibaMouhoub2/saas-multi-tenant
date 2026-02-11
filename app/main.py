from fastapi import FastAPI, Depends, Header, HTTPException
from app.auth import get_tenant_from_api_key
from app.document_loader import load_documents
from app.search_engine import search_answer

app= FastAPI(title="Tenant-Specific Q&A API")

#récupérer tenant depuis API key
def get_current_tenant(x_api_key: str = Header(...)):
    tenant = get_tenant_from_api_key(x_api_key)
    if not tenant:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return tenant

@app.get("/")
def home():
    return {"message":"Api is running"}

@app.post("/ask")
def ask_question(question: str, tenant: str = Depends(get_current_tenant)):
    documents = load_documents(tenant)

    if not documents:
        return {
            "answer": None,
            "source": None,
            "message": "No documents for this client"
        }

    result = search_answer(question, documents)

    if not result:
        return {
            "answer": None,
            "source": None,
            "message": "No answer found for this client"
        }

    return result