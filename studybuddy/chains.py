
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

# Get the LLM model
llm = get_llm()

# STEP 1: Explanation Prompt Template
explain = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an AI and Machine Learning teacher. "
        "Explain the given topic specifically in the context "
        "of Large Language Models (LLMs) and Generative AI. "
        "Explain to a {level} learner in under 120 words. "
        "Use simple and technically correct language."
    ),
    ("human", "Explain {topic} in the context of LLMs.")
])

# First Chain
explain_chain = explain | llm | StrOutputParser()


# STEP 2: Revision Points Prompt Template

points = ChatPromptTemplate.from_template(
    """Convert the explanation into exactly 3 short revision points.

    Follow these technical facts:
    - Tokens are pieces of text processed by LLMs.
    - Higher temperature increases randomness; lower temperature
      makes responses more predictable.
    - Context window is the maximum amount of tokens a model
      can process in a single interaction.

    Do not reverse these meanings.
    Do not add unrelated information.

    Explanation:
    {text}
    """
)

# Second Chain
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points
    | llm
    | StrOutputParser()
)


# STEP 3: Test three topics
if __name__ == "__main__":

    topics = [
        {"level": "college", "topic": "tokens"},
        {"level": "college", "topic": "temperature"},
        {"level": "college", "topic": "context window"},
    ]

    results = study_chain.batch(topics)

    print("\n===== STUDYBUDDY DAY 4 =====")

    for topic, result in zip(topics, results):
        print("\nTopic:", topic["topic"])
        print("Revision Points:")
        print(result)
        print("-----------------------------")


from studybuddy.schemas import FlashcardSet, QuizQuestion



def make_flashcards(topic):
    card_maker = get_llm().with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}."
    )

    if len(result.cards) != 5:
        raise ValueError("Expected exactly 5 flashcards")

    return result


def make_quiz(topic):
    quiz_maker = get_llm().with_structured_output(
        QuizQuestion
    )

    questions = []

    for i in range(3):
        result = quiz_maker.invoke(
            f"Create one beginner-friendly multiple-choice question "
            f"about {topic}. Include exactly 4 options. "
            f"Set correct_index to the zero-based index (0 to 3) "
            f"of the correct answer."
        )

        if len(result.options) != 4:
            raise ValueError("Expected exactly 4 options")

        if not 0 <= result.correct_index <= 3:
            raise ValueError("Invalid correct answer index")

        questions.append(result)

    return questions


from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

# Get the LLM
llm = get_llm()

# Summary prompt
summary_prompt = ChatPromptTemplate.from_template(
    "You are StudyBuddy, an AI study assistant. "
    "Summarise the following content for a beginner "
    "in 5 clear bullet points:\n\n{text}"
)

# Summary chain
summarise_chain = summary_prompt | llm | StrOutputParser()


# Stuff summarisation
def stuff_summarise(documents):
    text = "\n\n".join(doc.page_content for doc in documents)
    return summarise_chain.invoke({"text": text[:8000]})


# Map-Reduce summarisation
def map_reduce_summarise(documents):

    # Map: Summarise each document separately
    page_summaries = summarise_chain.batch([
        {"text": doc.page_content}
        for doc in documents
    ])

    # Reduce: Summarise all individual summaries
    combined_text = "\n\n".join(page_summaries)

    return summarise_chain.invoke({"text": combined_text})


if __name__ == "__main__":
    print("\n===== STUDYBUDDY SUMMARISATION =====")
    
    from studybuddy.loaders import load_all

    docs = load_all()

    print("\n--- STUFF SUMMARY ---")
    print(stuff_summarise(docs))

    print("\n--- MAP-REDUCE SUMMARY ---")
    print(map_reduce_summarise(docs))
