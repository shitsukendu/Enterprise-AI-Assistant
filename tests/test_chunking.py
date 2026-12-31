from app.services.chunking_service import chunk_text


def test_text_chunking():

    sample_text = "A" * 1565

    chunks = chunk_text(
        sample_text,
        chunk_size=500,
        chunk_overlap=50
    )

    assert len(chunks) > 1
    assert all(len(chunk) <= 500 for chunk in chunks)

    # Check overlapping characters
    assert chunks[0][-50:] == chunks[1][:50]

    print("Text Chunking Successful!")
    print("Total Chunks:", len(chunks))
    print("Chunk Sizes:", [len(chunk) for chunk in chunks])