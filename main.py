import os
from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()
api_key = os.getenv("PINECONE_API_KEY")

pc = Pinecone(api_key=api_key)
index = pc.Index("company-knowledge")
model = SentenceTransformer('all-MiniLM-L6-v2')

user_question = "כמה ימי חופשה מגיעים לי?" 

question_vector = model.encode(user_question).tolist()

print("מחפש במחלקת HR...")
results = index.query(
    vector=question_vector,
    top_k=1,
    include_metadata=True,
    filter={"dept": "HR"}
)

print("\nתוצאות החיפוש:")
if results['matches']:
    match = results['matches'][0]
    print(f"- תוכן: {match['metadata']['text']}")
    print(f"- ציון רלוונטיות: {match['score']}")
else:
    print("לא נמצאו תוצאות מתאימות למחלקה זו.")

    

    