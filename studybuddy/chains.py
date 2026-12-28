from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizQuestion,QuizSet

llm = get_llm()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])

explain_chain = explain_prompt | llm | StrOutputParser()

points_prompt = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
def make_flashcards(topic):
    card_maker = get_llm().with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner flashcards about {topic}."
    )

    return result
def make_quiz(topic):
    quiz_maker = get_llm().with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"""Create exactly 3 beginner quiz questions about {topic}.
        Each question must have exactly 4 options.
        The correct_index must be between 0 and 3."""
    )

    for question in result.questions:
        if len(question.options) != 4:
            raise ValueError("Each question must have 4 options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index.")

    return result
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following study notes for a beginner "
    "in simple language with 5 important bullet points:\n\n{text}"
)

summarise_chain = summarise_prompt | get_llm() | StrOutputParser()
