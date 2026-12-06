import json
import pytest
from memor import Reasoning, ReasoningSegment, MemorValidationError

TEST_CASE_NAME = "Reasoning tests"


def test_segment_text1():
    segment = ReasoningSegment(text="Let me think.")
    assert segment.text == "Let me think."


def test_segment_text2():
    segment = ReasoningSegment()
    segment.update_text("Hmm.")
    assert segment.text == "Hmm."


def test_segment_text3():
    with pytest.raises(MemorValidationError, match=r"Invalid value. `text` must be a string."):
        _ = ReasoningSegment(text=2)


def test_segments():
    with pytest.raises(MemorValidationError, match=r"Invalid value. `segments` must be a list of `ReasoningSegment`."):
        _ = Reasoning(segments=["Step 1."])


def test_add_segment1():
    reasoning = Reasoning(segments=[ReasoningSegment(text="Step 1.")])
    reasoning.add_segment(ReasoningSegment(text="Step 2."))
    assert reasoning.text == "Step 1.\nStep 2."


def test_add_segment2():
    reasoning = Reasoning()
    with pytest.raises(MemorValidationError, match=r"Invalid reasoning segment. It must be an instance of `ReasoningSegment`."):
        reasoning.add_segment("Step 1.")


def test_text():
    reasoning = Reasoning(segments=[ReasoningSegment(text="Step 1."), ReasoningSegment(text="Step 2.")])
    assert reasoning.text == "Step 1.\nStep 2."
    assert str(reasoning) == "Step 1.\nStep 2."
    assert repr(reasoning) == "Reasoning(text=Step 1.\nStep 2.)"


def test_json1():
    reasoning1 = Reasoning(segments=[ReasoningSegment(text="Step 1."), ReasoningSegment(text="Step 2.")])
    reasoning2 = Reasoning()
    reasoning2.from_json(reasoning1.to_json())
    assert reasoning1 == reasoning2


def test_json2():
    reasoning1 = Reasoning(segments=[ReasoningSegment(text="Step 1.")])
    reasoning2 = Reasoning()
    reasoning2.from_json(json.dumps(reasoning1.to_json()))
    assert reasoning1 == reasoning2


def test_json3():
    assert Reasoning(segments=[ReasoningSegment(text="Step 1.")]).to_dict() == {
        "type": "Reasoning", "segments": [{"type": "ReasoningSegment", "text": "Step 1."}]}


def test_json4():
    reasoning = Reasoning()
    with pytest.raises(MemorValidationError, match=r"Invalid reasoning structure. It should be a JSON object with proper fields."):
        reasoning.from_json({"segments": [{"text": 2}]})


def test_json5():
    segment = ReasoningSegment()
    with pytest.raises(MemorValidationError, match=r"Invalid reasoning segment structure. It should be a str or a JSON object with proper fields."):
        segment.from_json({"invalid": "structure"})


def test_json6():
    reasoning = Reasoning(segments=[ReasoningSegment(text="Step 1.")])
    data = reasoning.to_json()
    data["segments"][0]["text"] = "Changed"

    assert reasoning.segments[0].text == "Step 1."


def test_equality1():
    segment = ReasoningSegment(text="Step 1.")
    assert segment == ReasoningSegment(text="Step 1.")
    assert segment != "Step 1."
    assert str(segment) == "Step 1."
    assert repr(segment) == "ReasoningSegment(text=Step 1.)"
    assert segment.to_json() == segment.to_dict()

    restored_segment = ReasoningSegment()
    restored_segment.from_json(json.dumps(segment.to_json()))
    assert restored_segment == segment


def test_equality2():
    segment = ReasoningSegment(text="Step 1.")
    reasoning = Reasoning(segments=[segment])
    assert reasoning == Reasoning(segments=[ReasoningSegment(text="Step 1.")])
    assert reasoning != "Step 1."
    assert reasoning.to_json() == reasoning.to_dict()

