"""Tests for the main module."""

from my_package import hello


def test_hello_default():
    """Test hello with default argument."""
    assert hello() == "Hello, World!"


def test_hello_with_name():
    """Test hello with a custom name."""
    assert hello("Python") == "Hello, Python!"
