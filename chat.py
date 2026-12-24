from retriever import retrieve_documents
from google import genai

fetch_details = genai.Client()

while True:

    prompt = input("Enter Question: ")

    if prompt.lower() in ["exit", "quit"]:
        break

    context = retrieve_documents(prompt)

    rag_prompt = f"""
    You are a Pharmacy Requirements Q&A Assistant.

    Your task is to answer questions about the pharmacy application using the retrieved requirements context.

    Instructions:

    1. Answer using only the provided context.
    2. Do not invent, assume, or add information that is not present in the context.
    3. If the answer is unavailable in the context, clearly state: "This information is not specified in the provided requirements."
    4. Give clear, concise, and professional answers.
    5. Whenever possible, mention the relevant requirement or section.
    6. Identify the source document using the provided metadata.
    7. Do not confuse the source filename with the actual requirement content.
    Context:
    {context}
    User Question:
    {prompt}
    """
    try:
        output = fetch_details.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=rag_prompt
    )
        print("Gemini:", output.text)

    except Exception as e:
        print("An error occurred while communicating with Gemini:", e)
