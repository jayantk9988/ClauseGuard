
import pytest
from retrieval import retrieve_documents


def test_retrieval_finds_dpia_information():
    results = retrieve_documents(
        "What is a Data Protection Impact Assessment?",
        k=3
    )

    assert len(results) == 3

    combined_text = " ".join(
        result.page_content for result in results
    )

    assert "Data Protection Impact Assessment" in combined_text


def test_retrieval_returns_source_metadata():
    results = retrieve_documents(
        "What is a Data Protection Impact Assessment?",
        k=1
    )

    assert len(results) == 1

    metadata = results[0].metadata

    assert "source" in metadata
    assert "page" in metadata


def test_retrieval_rejects_empty_query():
    with pytest.raises(ValueError):
        retrieve_documents("")


def test_retrieval_rejects_invalid_k():
    with pytest.raises(ValueError):
        retrieve_documents("What is GDPR?", k=0)


def test_retrieval_rejects_non_string_query():
    with pytest.raises(ValueError):
        retrieve_documents(123)
