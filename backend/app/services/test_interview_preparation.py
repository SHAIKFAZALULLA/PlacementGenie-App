from app.services.interview_preparation import evaluate_answer, prepare_questions


def test_prepare_backend_questions() -> None:
    result = prepare_questions(role="Backend Developer", limit=3)
    assert len(result) == 3
    assert all(item.role == "Backend Developer" for item in result)


def test_prepare_questions_can_filter_category() -> None:
    result = prepare_questions(role="Backend Developer", category="behavioral")
    assert len(result) == 1
    assert result[0].category == "behavioral"


def test_unknown_role_returns_empty() -> None:
    assert prepare_questions(role="Astronaut") == []


def test_answer_evaluation_rewards_focus_and_detail() -> None:
    question = prepare_questions(role="Backend Developer", limit=1)[0]
    short = evaluate_answer(question=question, answer="It uses HTTP.")
    detailed = evaluate_answer(
        question=question,
        answer=(
            "A REST API exposes resources over HTTP and uses status codes to communicate outcomes. "
            "For example, a GET retrieves a resource while POST creates one. I validate requests, "
            "return useful errors, and test the API so clients can depend on consistent behavior."
        ),
    )
    assert detailed.score > short.score
    assert detailed.improvements


def test_software_engineer_role_has_questions() -> None:
    result = prepare_questions(role="Software Engineer", limit=10)
    assert len(result) >= 3
    assert all(item.role == "Software Engineer" for item in result)
