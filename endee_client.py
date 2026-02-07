from endee import Endee


def get_index(name="docs_index"):
    """
    Connect to Endee and return the index.
    """
    endee = Endee()
    return endee.get_index(name)


def search_vectors(vector, top_k=3):
    """
    Search similar vectors in Endee.
    """
    index = get_index()

    results = index.query(
        vector=vector,
        top_k=top_k
    )

    return results
