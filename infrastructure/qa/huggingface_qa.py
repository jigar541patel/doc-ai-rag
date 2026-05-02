from transformers import pipeline

class HuggingFaceQA:
    def __init__(self):
        print("Loading QA model...")

        self.pipeline = pipeline(
            "question-answering",  # ✅ MUST be this
            model="distilbert-base-uncased-distilled-squad"
        )

    def answer(self, question, contexts):
        best_answer = ""
        best_score = 0
        best_context = ""

        for context in contexts:
            result = self.pipeline(
                question=question,
                context=context
            )

            if result["score"] > best_score:
                best_score = result["score"]
                best_answer = result["answer"]
                best_context = context

        return best_answer, best_context