import pytest
from bit_error_rate import BERChecker
from prbs_generator import PRBSGenerator
from channel_simulator import NoisyChannel


def test_no_errors():
    """
    Test BERChecker with identical sent and received sequences.
    
    Verifies that no errors are detected, the BER is zero,
    and error threshold is not exceeded.
    """
    checker = BERChecker(error_threshold=1)
    sent = [0, 1, 1, 0, 1]
    received = [0, 1, 1, 0, 1]
    checker.compare(sent, received)
    assert checker.error_count == 0
    assert checker.get_ber() == 0.0
    assert not checker.has_errors_exceeded()


def test_partial_errors_with_threshold():
    """
    Test BERChecker with some bit errors but below threshold.
    
    Compares sequences with 2 errors against a threshold of 2,
    verifying error count, BER calculation, and threshold logic.
    """
    checker = BERChecker(error_threshold=2)
    sent = [1, 0, 1, 0, 1]
    received = [1, 1, 0, 0, 1]
    checker.compare(sent, received)
    assert checker.error_count == 2
    assert pytest.approx(checker.get_ber(), 0.001) == 0.4
    # BERChecker should not flag errors when exactly at threshold
    assert not checker.has_errors_exceeded()


def test_threshold_exceeded():
    """
    Test BERChecker when error count exceeds threshold.
    
    Verifies detection and flagging of error conditions,
    correct error count and BER values.
    """
    checker = BERChecker(error_threshold=1)
    sent = [1, 1, 1, 0]
    received = [0, 0, 1, 0]
    checker.compare(sent, received)
    assert checker.error_count == 2
    assert pytest.approx(checker.get_ber(), 0.001) == 0.5
    assert checker.has_errors_exceeded()


def test_long_sequence_integration():
    """
    Integration test combining PRBS generation, channel noise simulation,
    and BER checking over a long bit sequence.
    
    Verifies BERChecker detects errors consistent with channel noise parameters,
    and threshold logic is correctly applied.
    """
    prbs = PRBSGenerator(poly_type='PRBS7', seed=0x7F, length=1000)
    sent_sequence = list(prbs.generate())

    channel = NoisyChannel(bit_error_rate=0.01, jitter_max=1, delay_bits=0)
    received_sequence = channel.transmit(sent_sequence)

    checker = BERChecker(error_threshold=20)
    checker.compare(sent_sequence, received_sequence)

    # Expect some errors due to noise
    assert checker.error_count > 0
    # BER approximately consistent with channel bit error rate (allow margin)
    assert 0.005 < checker.get_ber() < 0.015
    # Threshold likely not exceeded given error allowance
    assert not checker.has_errors_exceeded()


def test_sequence_length_mismatch():
    """
    Test BERChecker behavior with differing sequence lengths.
    
    The comparison only processes bits up to the length of the shorter sequence.
    Verifies error count, total bits counted, and BER are accurate in this scenario.
    """
    checker = BERChecker(error_threshold=0)
    sent = [0, 1, 0, 1, 1]
    received = [0, 1, 0]
    checker.compare(sent, received)
    assert checker.error_count == 0
    assert checker.total_bits == 3
    assert checker.get_ber() == 0.0
