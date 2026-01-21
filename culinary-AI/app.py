from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# Load the vector DB
embedding = OllamaEmbeddings(model="nomic-embed-text")
db = Chroma(persist_directory="chroma_db", embedding_function=embedding)

# Initialize LLM
llm = OllamaLLM(model="llama3", temperature=0.3)

# Create retriever
retriever = db.as_retriever(search_kwargs={"k": 3})

# Create prompt template
template = """You are a helpful culinary AI assistant. Answer the question based on the recipe database provided.
Be specific, friendly, and include relevant details like ingredients, cooking time, and nutrition when applicable.

Context: {context}

Question: {question}

Answer:"""

prompt = PromptTemplate.from_template(template)

# Format documents function
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# Create the chain using LCEL (LangChain Expression Language)
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

def get_answer(query):
    """Get answer from the RAG chain"""
    if not query or query.strip() == "":
        return "Please enter a question about recipes or cooking!"
    
    try:
        response = rag_chain.invoke(query)
        return response
    except Exception as e:
        return f"Sorry, I encountered an error: {str(e)}"
