from pi import get_pi_100_digits
def test_pi_precision():
    pi_100 = get_pi_100_digits()
    assert len(pi_100) == 101
    assert pi_100.startswith("3.")
    expected_prefix = "3.14159265358979323846264338327950288419716939937510"
    assert pi_100.startswith(expected_prefix)
