import pytest

from gradecalc import main, needed_score


def test_normal_case():
    assert needed_score(80, 20, 82) == 90


def test_already_secured_returns_zero():
    assert needed_score(100, 20, 50) == 0


def test_unreachable_is_above_100():
    assert needed_score(50, 20, 90) > 100


def test_weight_100_means_target():
    assert needed_score(0, 100, 75) == 75


@pytest.mark.parametrize("args", [(80, 0, 90), (-1, 20, 90), (80, 20, 101), (float("nan"), 20, 90)])
def test_bad_input_raises(args):
    with pytest.raises(ValueError):
        needed_score(*args)


def test_command_line_output(capsys):
    main(["80", "20", "82"])
    assert capsys.readouterr().out == "You need 90.00 on the final.\n"


def test_rounds_up_so_score_is_enough():
    # regression: 86.001 needs 100.0033..., which was rounded down to "reachable" 100
    assert needed_score(80, 30, 86.001) == 100.01


def test_unreachable_message(capsys):
    main(["50", "20", "90"])
    assert capsys.readouterr().out == "Not reachable: you would need 250.00 on the final.\n"
