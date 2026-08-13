from app.utils.file_utils import safe_filename

def test_safe_filename():
    assert safe_filename("Production RAG!") == "production_rag"
