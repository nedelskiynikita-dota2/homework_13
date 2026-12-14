def normalize_tag(text):
    # Treat U+2800 as whitespace at the edges, as required by the tag format.
    edge_text = text.replace("\u2800", " ")
    start = len(edge_text) - len(edge_text.lstrip())
    end = len(edge_text.rstrip())
    tag = text[start:end]
    if not tag:
        raise ValueError("Tag must not be empty")
    return tag.lower()
