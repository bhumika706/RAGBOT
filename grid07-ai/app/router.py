from langchain.vectorstores import FAISS
from langchain.embeddings imort OpenAIEmbeddings
from personas import PERSONAS

#Initialize embeddings
embeddings=OpenAIEmbeddings()
 #Prepare data
 texts=list(PERSONAS.values())
ids=list(PERSONAS.keys())

#create vector store
vectore store = FAISS.from_texts(
 texts,
 embeddings,
 metadatas=[{"id":i} for i in ids]
)

# Routing function
def rout_post_to_bots(post_content:str,threshold: float=):
    results=vectorstore.similarity_search_with_score(post_content,k=)

    matched=[]
for doc,score in results:
   similarity=1-score 
   if similarity >=threshold:
      matched.append(doc.metadata["id"])

return matched


