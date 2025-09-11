import pytest
from prbs_generator import PRBSGenerator

def test_prbs_basic_length_and_bits():
    """
    Test that PRBS generator produces a sequence of the correct length and valid bits.
    
    Creates a PRBS7 sequence of length 100 with default seed,
    then asserts that the output sequence length is exactly 100
    and all bits are either 0 or 1.
    """
    prbs = PRBSGenerator(poly_type='PRBS7', seed=0x7F, length=100)
    seq = list(prbs.generate())
    assert len(seq) == 100
    assert all(bit in (0, 1) for bit in seq)

def test_invalid_polynomial_raises():
    """
    Test that initializing PRBSGenerator with an invalid polynomial type raises ValueError.
    
    Attempts to create a PRBSGenerator with a non-existent polynomial key and
    verifies that a ValueError exception is raised.
    """
    with pytest.raises(ValueError):
        PRBSGenerator(poly_type='INVALID', seed=0x7F, length=10)

def test_reset_changes_sequence():
    """
    Test that resetting the PRBS generator seed changes the generated sequence.
    
    Generates a sequence with an initial seed, resets seed to a new value,
    generates another sequence, and verifies the two sequences differ.
    """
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
    """
    Parametrized test for various PRBS polynomials and sequence lengths.
    
    For each polynomial type and length pair, creates a PRBSGenerator,
    generates a sequence, and checks that the output length matches
    the requested length and bits are valid.
    """
    prbs = PRBSGenerator(poly_type=poly, seed=0x7F, length=length)
    seq = list(prbs.generate())
    assert len(seq) == length
    assert all(bit in (0,1) for bit in seq)
