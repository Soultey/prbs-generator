import pytest
from channel_simulator import NoisyChannel


def test_no_noise_no_jitter_no_delay():
    """
    Test the channel with no impairments.
    
    Verifies that with zero bit error rate, zero jitter max, and zero delay bits,
    the output sequence is identical to the input sequence.
    """
    channel = NoisyChannel(bit_error_rate=0.0, jitter_max=0, delay_bits=0)
    input_seq = [0, 1, 0, 1, 1, 0, 0, 1]
    output_seq = channel.transmit(input_seq)
    assert output_seq == input_seq, "No impairments should produce identical output"


def test_full_bit_error_rate_flip():
    """
    Test channel behavior with 100% bit error rate.
    
    Expects all bits to be flipped compared to input sequence when BER is set to 1.0.
    """
    channel = NoisyChannel(bit_error_rate=1.0, jitter_max=0, delay_bits=0)
    input_seq = [0]*50
    output_seq = channel.transmit(input_seq)
    assert all(bit == 1 for bit in output_seq), "With 100% BER, all bits should be flipped"


def test_jitter_reordering_works():
    """
    Test channel jitter functionality.
    
    Ensures that when jitter is enabled with a window size, bits are reordered locally,
    not lost or added, and output differs from input due to shuffling.
    """
    channel = NoisyChannel(bit_error_rate=0.0, jitter_max=3, delay_bits=0)
    input_seq = list(range(15))
    output_seq = channel.transmit(input_seq)
    assert len(output_seq) == len(input_seq)
    assert sorted(output_seq) == sorted(input_seq), "Jitter should reorder bits within window but not add/drop bits"
    assert output_seq != input_seq, "Output should differ due to jitter reordering"


def test_delay_zeros_mode_appended():
    """
    Test channel delay padding with zero bits mode.
    
    Verifies that delay bits are zero and prepended to the output sequence correctly.
    """
    channel = NoisyChannel(bit_error_rate=0.0, jitter_max=0, delay_bits=5, delay_mode='zeros')
    input_seq = [1, 0, 1]
    output_seq = channel.transmit(input_seq)
    assert output_seq[:5] == [0, 0, 0, 0, 0], "Delay bits should be zeros when delay_mode='zeros'"
    assert output_seq[5:] == input_seq


def test_delay_random_mode_length_and_values():
    """
    Test channel delay padding with random bits mode.
    
    Checks delay bits are valid random bits (0 or 1), correct length,
    and that original input sequence is appended after delay.
    """
    channel = NoisyChannel(bit_error_rate=0.0, jitter_max=0, delay_bits=5, delay_mode='random')
    input_seq = [1, 0, 1]
    output_seq = channel.transmit(input_seq)
    delay_bits = output_seq[:5]
    assert len(output_seq) == len(input_seq) + 5
    assert all(bit in (0, 1) for bit in delay_bits), "Delay bits in 'random' mode must be 0 or 1"
    assert output_seq[5:] == input_seq


@pytest.mark.parametrize("bit_error_rate", [0.0, 0.05, 0.1])
def test_bit_error_rate_effect(bit_error_rate):
    """
    Parametrized test for the bit error effect.
    
    Simulates channel with given bit error rate on a sequence of zeros.
    Asserts that the actual number of bit flips is within a reasonable tolerance
    to expected value given the probabilistic noise model.
    """
    channel = NoisyChannel(bit_error_rate=bit_error_rate, jitter_max=0, delay_bits=0)
    input_seq = [0]*1000
    output_seq = channel.transmit(input_seq)
    errors = sum(1 for sent_bit, recv_bit in zip(input_seq, output_seq) if sent_bit != recv_bit)
    expected = 1000 * bit_error_rate
    # Allow 25% relative tolerance plus margin due to randomness
    assert abs(errors - expected) < 0.25 * expected + 5
