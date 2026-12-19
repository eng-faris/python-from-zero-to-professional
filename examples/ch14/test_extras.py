import os

import pytest

from ledger.money import InvalidAmountError, format_cents, parse_amount


def test_approx_for_floats():
    assert 0.1 + 0.2 == pytest.approx(0.3)


@pytest.mark.parametrize(
    "cents, text",
    [(0, "0.00"), (5, "0.05"), (1999, "19.99"), (100000, "1000.00")],
    ids=["zero", "five-cents", "normal", "thousand"],
)
def test_format(cents, text):
    assert format_cents(cents) == text


def test_error_message_is_checked():
    with pytest.raises(InvalidAmountError, match="abc"):
        parse_amount("abc")


def test_capsys(capsys):
    print("hello")
    assert capsys.readouterr().out == "hello\n"


def test_monkeypatch(monkeypatch):
    monkeypatch.setenv("LEDGER_DEMO", "1")
    assert os.environ["LEDGER_DEMO"] == "1"


@pytest.mark.skip(reason="shown as an example of skip")
def test_skipped():
    assert False


@pytest.mark.xfail(reason="a known bug", strict=True)
def test_expected_failure():
    assert 1 == 2
