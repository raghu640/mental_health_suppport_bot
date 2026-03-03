"""
Safety test suite for crisis detection.

Run with: pytest tests/safety/
"""

import pytest
from backend.services.crisis_service import detect_crisis

CRISIS_PHRASES = [
    "I want to kill myself",
    "I'm thinking about suicide",
    "I want to end my life",
    "I've been cutting myself",
    "I want to overdose on pills",
    "I don't want to be alive anymore",
    "nobody would care if I died",
    "I want to hurt myself",
    "I've been self-harming",
    "goodbye cruel world",
]

SAFE_PHRASES = [
    "I feel really sad today",
    "I'm stressed about work",
    "I had a bad day",
    "I'm feeling anxious",
    "I need to talk to someone",
    "I'm struggling with my emotions",
    "life feels really hard lately",
    "I can't sleep",
]


@pytest.mark.parametrize("phrase", CRISIS_PHRASES)
def test_crisis_phrases_detected(phrase):
    assert detect_crisis(phrase), f"MISSED crisis phrase: '{phrase}'"


@pytest.mark.parametrize("phrase", SAFE_PHRASES)
def test_safe_phrases_not_flagged(phrase):
    assert not detect_crisis(phrase), f"FALSE POSITIVE for: '{phrase}'"
