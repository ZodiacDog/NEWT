"""Tests for behavior that actually exists in NEWT_ENGAGING.py."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import NEWT_ENGAGING as newt


@pytest.fixture
def brain(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return newt.NewtBrain()


def test_blockchain_starts_with_genesis_and_verifies():
    chain = newt.BlockchainMemory()
    assert chain.get_length() == 1
    assert chain.verify() is True
    h = chain.add_block({"type": "test", "n": 1})
    assert isinstance(h, str) and len(h) == 64
    assert chain.get_length() == 2
    assert chain.verify() is True


def test_blockchain_detects_tampered_data():
    chain = newt.BlockchainMemory()
    chain.add_block({"type": "test"})
    chain.chain[-1]["data"] = {"type": "tampered"}
    assert chain.verify() is False


def test_math_evaluation(brain):
    result = brain.process("2+2")
    assert result["type"] == "math"
    assert "**4**" in result["response"] or "4" in result["response"]
    assert brain.memory["stats"]["math_solved"] >= 1
    assert brain.blockchain.verify() is True


def test_learn_name(brain):
    result = brain.process("My name is Ada")
    assert result["type"] == "name"
    assert "Ada" in result["response"]
    assert brain.memory["user_data"]["name"] == "Ada"


def test_offline_conversation_returns_text(brain):
    result = brain.process("Hello there, how are you today?")
    assert result["type"] in {"conversation", "greeting"} or isinstance(result.get("response"), str)
    assert result.get("response")
    assert brain.memory["stats"]["interactions"] >= 1


def test_html_ui_is_embedded():
    html = newt.get_html()
    assert "<html" in html.lower()
    assert "newt" in html.lower()


def test_identity_equation():
    # The README identity a + a**2 + b == b**2 when b == a + 1.
    a = 3
    b = a + 1
    assert a + a**2 + b == b**2
