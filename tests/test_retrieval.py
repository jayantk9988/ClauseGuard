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