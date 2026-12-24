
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
