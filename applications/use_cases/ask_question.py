from domain.models import AnswerResult

def ask_question(question, document, vector_store, embedding_service, qa_service):
    query_embedding = embedding_service.embed_query(question)
    indices = vector_store.search(query_embedding)

    contexts = [document.chunks[i] for i in indices]

    answer, source = qa_service.answer(question, contexts)

    return AnswerResult(answer=answer, source=source)