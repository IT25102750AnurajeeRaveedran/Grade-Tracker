"""
Unit tests for Grade Tracker
Run with: python -m pytest test_grade_tracker.py -v
"""

import pytest
from grade_tracker import get_letter_grade, add_subject, delete_subject


def test_letter_grade_A():
    assert get_letter_grade(90) == "A"
    assert get_letter_grade(75) == "A"

def test_letter_grade_B():
    assert get_letter_grade(70) == "B"
    assert get_letter_grade(65) == "B"

def test_letter_grade_C():
    assert get_letter_grade(60) == "C"
    assert get_letter_grade(55) == "C"

def test_letter_grade_D():
    assert get_letter_grade(50) == "D"
    assert get_letter_grade(45) == "D"

def test_letter_grade_F():
    assert get_letter_grade(44) == "F"
    assert get_letter_grade(0)  == "F"

def test_add_subject_valid():
    data = {}
    add_subject(data, "Math", "85")
    assert "Math" in data
    assert data["Math"] == 85.0

def test_add_subject_invalid_grade(capsys):
    data = {}
    add_subject(data, "Math", "abc")
    assert "Math" not in data

def test_add_subject_out_of_range(capsys):
    data = {}
    add_subject(data, "Math", "150")
    assert "Math" not in data

def test_delete_subject():
    data = {"Math": 85.0}
    delete_subject(data, "Math")
    assert "Math" not in data

def test_delete_nonexistent(capsys):
    data = {}
    delete_subject(data, "Physics")
    captured = capsys.readouterr()
    assert "not found" in captured.out
