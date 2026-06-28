chat_history = {}


def save_chat(document_id: str, question: str, answer: str):
   
    if document_id not in chat_history:
        chat_history[document_id] = []

    chat_history[document_id].append({
        "question": question,
        "answer": answer
    })


def get_chat_history(document_id: str):
    

    return chat_history.get(document_id, [])