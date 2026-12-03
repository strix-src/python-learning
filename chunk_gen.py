def chunk_text(text, chunk_size, overlap):
    start = 0
    step = chunk_size - overlap

    if step <= 0:
        raise ValueError("chunk_size must be greater than overlap")
    if not text:
        raise ValueError("Text cannot be empty")

    while start < len(text):
        chunk = text[start : start + chunk_size]
        yield chunk
        start += step


if __name__ == "__main__":
    text = input("Please enter the text:\n")
    chunk_size = int(input("Please enter the chunk_size:\n"))
    overlap = int(input("Please enter the overlap:\n"))

    print("\n---result---")
    for chunk in chunk_text(text, chunk_size, overlap):
        print(chunk)
