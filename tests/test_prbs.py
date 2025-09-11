import pytest
from prbs_generator import PRBSGenerator

def test_prbs_basic_length_and_bits():
    prbs = PRBSGenerator(poly_type='PRBS7', seed=0x7F, length=100)
    seq = list(prbs.generate())
    assert len(seq) == 100
    assert all(bit in (0, 1) for bit in seq)

def test_invalid_polynomial_raises():
    with pytest.raises(ValueError):
        PRBSGenerator(poly_type='INVALID', seed=0x7F, length=10)

def test_reset_changes_sequence():
    prbs = PRBSGenerator(poly_type='PRBS7', seed=0x7F, length=20)
    seq1 = list(prbs.generate())
    prbs.reset(0x3F)
    seq2 = list(prbs.generate())
    assert seq1 != seq2, "Resetting seed should produce different sequences"

@pytest.mark.parametrize("poly,length", [
    ('PRBS7', 50),
    ('PRBS9', 75),
    ('PRBS15', 100),
    ('PRBS23', 10)
])
def test_various_poly_lengths(poly, length):
    prbs = PRBSGenerator(poly_type=poly, seed=0x7F, length=length)
    seq = list(prbs.generate())
    assert len(seq) == length
    assert all(bit in (0,1) for bit in seq)
