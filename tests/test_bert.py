import pytest
from bit_error_rate import BERChecker
from prbs_generator import PRBSGenerator
from channel_simulator import NoisyChannel

def test_no_errors():
    checker = BERChecker(error_threshold=1)
    sent = [0, 1, 1, 0, 1]
    received = [0, 1, 1, 0, 1]
    checker.compare(sent, received)
    assert checker.error_count == 0
    assert checker.get_ber() == 0.0
    assert not checker.has_errors_exceeded()

def test_partial_errors_with_threshold():
    checker = BERChecker(error_threshold=2)
    sent = [1, 0, 1, 0, 1]
    received = [1, 1, 0, 0, 1]
    checker.compare(sent, received)
    assert checker.error_count == 2
    assert pytest.approx(checker.get_ber(), 0.001) == 0.4
    # Exactly at threshold should not exceed
    assert not checker.has_errors_exceeded()

def test_threshold_exceeded():
    checker = BERChecker(error_threshold=1)
    sent = [1, 1, 1, 0]
    received = [0, 0, 1, 0]
    checker.compare(sent, received)
    assert checker.error_count == 2
    assert pytest.approx(checker.get_ber(), 0.001) == 0.5
    assert checker.has_errors_exceeded()

def test_long_sequence_integration():
    prbs = PRBSGenerator(poly_type='PRBS7', seed=0x7F, length=1000)
    sent_sequence = list(prbs.generate())

    channel = NoisyChannel(bit_error_rate=0.01, jitter_max=1, delay_bits=0)
    received_sequence = channel.transmit(sent_sequence)

    checker = BERChecker(error_threshold=20)
    checker.compare(sent_sequence, received_sequence)

    # BERChecker should detect some errors due to noise
    assert checker.error_count > 0
    # BER should be roughly consistent with channel bit error rate, allow approx 50% margin
    assert 0.005 < checker.get_ber() < 0.015
    # Threshold not likely exceeded here as 20 errors allowed
    assert not checker.has_errors_exceeded()

def test_sequence_length_mismatch():
    checker = BERChecker(error_threshold=0)
    sent = [0, 1, 0, 1, 1]
    received = [0, 1, 0]
    checker.compare(sent, received)
    # Compare operates only over minimum length (3 here)
    assert checker.error_count == 0
    assert checker.total_bits == 3
    assert checker.get_ber() == 0.0
