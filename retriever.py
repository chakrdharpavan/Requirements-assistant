
import chromadb

client = chromadb.Client()
collection = client.create_collection(name="real_data")

document_files = [
    "documents/pharmacy_brd.txt",
    "documents/pharmacy_frd.txt",
]

all_chunks = []
all_metadata = []
all_ids = []

for file_path in document_files:

    with open(file_path, "r") as file:
        text = file.read()

    lines = text.splitlines()

    chunks = []
    current_chunk = []
    pending_heading = ""

    for line in lines:

        if line.startswith("## "):

            
            if line.strip() == "## 3. Functional Requirements":
                pending_heading = line
                continue

            if current_chunk:
                chunks.append("\n".join(current_chunk))

            current_chunk = []

            if pending_heading:
                current_chunk.append(pending_heading)
                pending_heading = ""

            current_chunk.append(line)

        else:
            current_chunk.append(line)

    if current_chunk:
        chunks.append("\n".join(current_chunk))

    for i, chunk in enumerate(chunks):

        all_chunks.append(chunk)

        all_ids.append(f"{file_path}_{i}")

        all_metadata.append({
            "source": file_path
        })


collection.add(
    ids=all_ids,
    documents=all_chunks,
    metadatas=all_metadata
)

def retrieve_documents(user_question):

    output = collection.query(
        query_texts=[user_question],
        n_results=6,
        include=["documents", "metadatas"]
    )

    retrieved_documents = output["documents"][0]
    retrieved_metadata = output["metadatas"][0]

    context = ""

    for document, metadata in zip(
        retrieved_documents,
        retrieved_metadata
    ):

        context += f"""
    Source: {metadata['source']}
    Requirement: {document}
    """

    return context


print("Total chunks:", collection.count())
