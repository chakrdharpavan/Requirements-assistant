# Pharmacy Requirements Q&A Assistant

A small RAG (retrieval-augmented generation) assistant that answers questions
about a pharmacy application's requirements. It searches the requirement documents, finds the most relevant sections,
asks Gemini model to answer using only those sections. The model is
instructed to reply that the information is "not specified" when the answer
is not in the documents.

The documents in this repository are **sample documents I wrote myself** for a
made up pharmacy application. They contain no real company or customer data.

## How it works

1. When the program starts, `retriever.py` reads the requirement documents
   (`pharmacy_brd.txt` and `pharmacy_frd.txt`) and splits each one into
   sections, starting a new section at every `##` heading. The
   "Functional Requirements" heading is kept together with the first
   sub-section that follows it.
2. The sections are stored in an in-memory ChromaDB collection, along with the
   name of the file each one came from. The index is rebuilt every time the
   program starts.
3. When you ask a question, `retrieve_documents` finds the 6 sections closest in
   meaning to it and combines them, with their source file names, into context.
4. `chat.py` sends the question and this context to the Gemini model, with
   instructions to answer only from the provided context, to name the source
   document, and to reply "This information is not specified in the provided
   requirements." if the answer is not there.
5. The answer is printed. If the model call fails, an error message is shown
   and the program continues.

## Tech used

Python, ChromaDB, Google Gemini API (`google-genai`).

## Project structure

```
documents/           sample requirement documents (BRD and FRD)
retriever.py         splits and stores the documents, and finds relevant sections
chat.py              the question-and-answer loop
requirements.txt     Python libraries needed
```

## How to run it

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY="your-key-here"
python chat.py
```

Type `exit` or `quit` to stop. 

## Example

Question:-
What is the business objective of the pharmacy application?
Answer:-
The business objective of the pharmacy application is to develop a new application that consolidates the entire manual process into one system. This is intended to mitigate time and reduce human intervention 
(Source: *documents/pharmacy_brd.txt*, Section: 2. Business objective).

Question:-
Does the application support online payment through UPI?
Answer:-
Yes, the application supports payment through UPI. 

**Source:** `documents/pharmacy_brd.txt`, Section 9 (Acceptance Criteria) states that users can pay cash through UPI or online.
**Source:** `documents/pharmacy_frd.txt`, Section 6 (Business Rules) states that customers can pay through UPI/Card.

## Limitations

- Sections are split at `## ` headings, so a very long section becomes one
  large piece. The special handling for the "Functional Requirements" heading
  is written for these documents and won't fit others automatically.
- The search always returns 6 sections, even when none is relevant. Refusing
  to answer depends on the model following the instruction, not on a distance
  check.
- Search uses only the latest question, so short follow-ups like
  "And for expired items?" may not find the right sections.
- The index is rebuilt on every run and not saved to disk.
- Tested by hand on a small set of questions.
