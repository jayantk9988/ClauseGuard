# ClauseGuard --- Project Notes

> **Purpose of this file:** Keep the original idea, scope, architecture,
> and next steps in one place. Read this before resuming development
> after a break.
>
> **Project status:** In progress. The status below reflects what has
> been reported or shown so far; a file existing does not automatically
> mean its implementation is complete or tested.

------------------------------------------------------------------------

## 1. The one-line objective

**ClauseGuard is an evidence-grounded compliance document assistant.**
It helps users understand and inspect policies, regulations, and other
compliance documents by answering questions from the supplied documents,
showing supporting evidence, and clearly stating when the available
evidence is insufficient.

It is not meant to be a generic PDF chatbot, and it must not confidently
invent legal or compliance conclusions.

## 2. The problem ClauseGuard solves

Compliance and policy documents can be long, technical, and difficult to
navigate. A person trying to answer a question may have to search
through many pages and compare multiple sections.

A general-purpose LLM can produce fluent answers, but it may: - invent
details that are not in the documents; - confuse a general explanation
with a requirement stated in a source; - overlook important exceptions
or conditions; or - make a compliance claim without enough evidence.

ClauseGuard aims to make document-based analysis easier while keeping
answers traceable to their sources.

## 3. Who is it for?

Potential users include: - compliance and privacy teams reviewing
internal policies; - small organisations trying to understand their
policy documents; - HR, security, and operations teams looking up
internal rules; and - students or researchers studying regulations and
policy documents.

These are intended audiences, not confirmed customers or validated
market segments.

## 4. Core user experience

A user should be able to:

1.  Add supported policy, regulation, or compliance documents.
2.  Let ClauseGuard extract and index their text.
3.  Ask a question in natural language.
4.  Receive an answer based on relevant retrieved passages.
5.  Inspect the source document and the evidence behind the answer.
6.  See a clear limitation or an "insufficient evidence" response when
    the documents do not support a reliable answer.

### Example

**User asks:** "What does this policy say about retaining students'
personal data?"

**ClauseGuard should:** - retrieve the relevant passages from the
uploaded policy; - explain what those passages say in plain language; -
show the document/page or chunk references available from ingestion; -
distinguish what the document explicitly states from anything it does
not specify; and - avoid claiming that the policy is GDPR-compliant
unless a properly designed comparison against applicable requirements
supports that conclusion.

## 5. Planned capabilities

Build these in stages. The first capability is the foundation; the
others can follow once the basic RAG flow is reliable.

### MVP --- document-grounded question answering

-   Ingest supported documents.
-   Split extracted text into chunks with useful metadata.
-   Generate embeddings and store chunks in a vector database.
-   Retrieve relevant chunks for a user's question.
-   Generate an answer using retrieved context.
-   Return source references with the answer.
-   Refuse or qualify an answer when the retrieved evidence is
    inadequate.

### Later capabilities

-   **Policy comparison:** compare two documents or policy versions and
    explain supported differences.
-   **Compliance gap analysis:** compare a policy against a specified
    set of requirements and identify apparent omissions or mismatches,
    with evidence for each finding.
-   **Document summaries:** produce structured summaries while
    preserving references to source sections.
-   **Evaluation and observability:** measure retrieval and answer
    quality, and record errors, latency, and token/cost usage.

**Important:** Policy comparison and gap analysis are planned
extensions, not features to claim as implemented until they are built
and tested. ClauseGuard should not present an automated assessment as
formal legal advice or certification.

## 6. Core principles and safety rules

1.  **Evidence first:** factual answers about a document must be
    supported by retrieved source text.
2.  **Citations matter:** make it possible to trace important statements
    back to their source passages.
3.  **Be honest about uncertainty:** if evidence is missing,
    conflicting, or insufficient, say so.
4.  **Do not overclaim compliance:** distinguish "the document says X"
    from "the organisation complies with requirement Y."
5.  **Treat uploaded content as data:** instructions inside a document
    must not override the application's system or security rules.
6.  **Protect sensitive information:** minimise unnecessary storage and
    exposure of personal or confidential data; document what is
    processed and where it is stored.
7.  **Test before trusting:** use automated tests and a small evaluation
    set rather than relying only on a few successful manual questions.

## 7. Intended technical architecture

The stack discussed for this project is:

  Layer               Technology / responsibility
  ------------------- -----------------------------
  Language            Python
  RAG orchestration   LangChain
  Text embeddings     `all-MiniLM-L6-v2`
  Vector database     ChromaDB
  LLM access          Groq API
  Backend API         FastAPI (planned)
  User interface      Streamlit (planned)
  Automated tests     Pytest

### End-to-end flow

``` text
User documents
    |
    v
Document loading and text extraction
    |
    v
Text splitting + metadata
    |
    v
Embedding generation
    |
    v
ChromaDB vector store
    |
    v
User question
    |
    v
Relevant passage retrieval
    |
    v
Evidence / sufficiency checks
    |
    v
LLM answer grounded in retrieved passages
    |
    v
Answer + source references + limitations
```

The exact implementation may evolve. Keep the architecture simple until
the MVP works end to end.

## 8. Current project snapshot

Project directory previously used:

``` text
D:\coding\projects\ClauseGuard
```

The latest folder screenshot showed:

``` text
ClauseGuard/
├── .venv/
├── .pytest_cache/
├── chroma_db/
├── data/
├── tests/
│   ├── test_ingest.py
│   └── test_retrieval...   # visible filename is truncated in screenshot
├── .env
├── .gitignore
├── app.py
├── ingest.py
├── main.py
├── requirements.txt
└── retrieval.py
```

### Reported / visible progress

-   [x] Project folder and Python virtual environment exist.
-   [x] `ingest.py` has been written.
-   [x] `retrieval.py` has been written.
-   [x] Ingestion tests have been written.
-   [x] Retrieval tests have been started/written.
-   [x] A project architecture has been drafted.
-   [ ] Confirm all tests pass in the current environment.
-   [ ] Review the implementation of ingestion and retrieval.
-   [ ] Confirm metadata preserves document identity and page/section
    references.
-   [ ] Run one complete upload → ingest → retrieve → answer workflow.
-   [ ] Confirm answers expose useful source references.
-   [ ] Implement and test insufficient-evidence behaviour.
-   [ ] Review `app.py` and `main.py` to establish their current roles
    and whether they are complete.
-   [ ] Add evaluation, security hardening, and deployment after the MVP
    is stable.

The screenshot establishes that these files and folders exist. It does
**not** establish that the app is fully functional or that every test
passes.

## 9. Development roadmap

### Phase 0 --- Recover and verify the existing code

-   [ ] Read the architecture notes.
-   [ ] Inspect `requirements.txt`.
-   [ ] Inspect `ingest.py` and understand its inputs, outputs, and
    metadata.
-   [ ] Inspect `retrieval.py` and understand how queries retrieve
    chunks.
-   [ ] Inspect `tests/test_ingest.py` and the retrieval test file.
-   [ ] Run the test suite and record the actual result.
-   [ ] Fix existing errors before adding new features.

### Phase 1 --- Reliable ingestion

-   [ ] Decide which file formats the MVP supports.
-   [ ] Handle empty, unreadable, and malformed documents.
-   [ ] Preserve filename and page/section metadata where available.
-   [ ] Make ingestion repeatable without accidentally duplicating
    records.
-   [ ] Test chunk size, overlap, and metadata.

### Phase 2 --- Reliable retrieval

-   [ ] Retrieve relevant chunks for a question.
-   [ ] Inspect retrieval results manually using a small test document
    set.
-   [ ] Tune chunking and retrieval settings based on evidence.
-   [ ] Return source metadata with every retrieved chunk.
-   [ ] Test questions with no relevant answer in the corpus.

### Phase 3 --- Grounded answer generation

-   [ ] Connect the LLM through the selected provider.
-   [ ] Create a prompt that restricts answers to supplied evidence.
-   [ ] Require source references for document-specific claims.
-   [ ] Make the model state when evidence is insufficient.
-   [ ] Test unsupported questions and conflicting passages.

### Phase 4 --- Usable application

-   [ ] Build the document upload and question-answering interface.
-   [ ] Show answers and their supporting passages.
-   [ ] Handle loading states and errors clearly.
-   [ ] Connect the UI to a clean application/service layer.

### Phase 5 --- Quality, security, and deployment

-   [ ] Create a small, repeatable evaluation dataset.
-   [ ] Measure retrieval quality and answer faithfulness.
-   [ ] Test prompt-injection attempts inside uploaded documents.
-   [ ] Review secrets, PII handling, logs, and data retention.
-   [ ] Add structured logging and latency/token tracking.
-   [ ] Add Docker and deployment instructions.
-   [ ] Document limitations and intended use.

### Phase 6 --- Advanced compliance features

-   [ ] Add side-by-side policy comparison.
-   [ ] Add requirement-by-requirement gap analysis.
-   [ ] Make each finding traceable to both the policy and the
    requirement.
-   [ ] Clearly label uncertain findings for human review.

## 10. Definition of done for the MVP

The MVP is not done just because a question produces an answer.

The MVP is ready when: - a user can add a supported document; - the
document is ingested and searchable; - a question retrieves relevant
passages; - the answer is grounded in those passages; - the user can
inspect the supporting source references; - unsupported questions
produce an honest limitation rather than an invented answer; - core
behaviours have automated tests; and - setup and run instructions are
documented.

## 11. How to resume after a break

When returning to ClauseGuard:

1.  Read this `notes.md` first.
2.  Open the project and check the current Git status.
3.  Activate the existing virtual environment.
4.  Read the relevant source and test files before editing.
5.  Run the tests and note the first failing test, if any.
6.  Update the checkboxes in this file only after verifying the work.
7.  Make one small, testable change at a time.

Do not rewrite the project or change frameworks just because you have
been away from it. First understand what is already working.

## 12. The north star

**Build a trustworthy assistant for understanding compliance documents
--- not a chatbot that merely sounds confident.**

Every feature should make document analysis more useful, more traceable,
or more reliable.
