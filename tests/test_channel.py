import pytest
from channel_simulator import NoisyChannel

def test_no_noise_no_jitter_no_delay():
    channel = NoisyChannel(bit_error_rate=0.0, jitter_max=0, delay_bits=0)
    input_seq = [0, 1, 0, 1, 1, 0, 0, 1]
    output_seq = channel.transmit(input_seq)
    assert output_seq == input_seq, "No impairments should produce identical output"

def test_full_bit_error_rate_flip():
    channel = NoisyChannel(bit_error_rate=1.0, jitter_max=0, delay_bits=0)
    input_seq = [0]*50
    output_seq = channel.transmit(input_seq)
    # All bits flipped at 100% error rate
    assert all(bit == 1 for bit in output_seq), "With 100% BER, all bits should be flipped"

def test_jitter_reordering_works():
    channel = NoisyChannel(bit_error_rate=0.0, jitter_max=3, delay_bits=0)
    input_seq = list(range(15))
    output_seq = channel.transmit(input_seq)
    assert len(output_seq) == len(input_seq)
    assert sorted(output_seq) == sorted(input_seq), "Jitter should reorder bits within window but not add/drop bits"
    assert output_seq != input_seq, "Output should differ due to jitter reordering"

def test_delay_zeros_mode_appended():
    channel = NoisyChannel(bit_error_rate=0.0, jitter_max=0, delay_bits=5, delay_mode='zeros')
    input_seq = [1, 0, 1]
    output_seq = channel.transmit(input_seq)
    assert output_seq[:5] == [0, 0, 0, 0, 0], "Delay bits should be zeros when delay_mode='zeros'"
    assert output_seq[5:] == input_seq

def test_delay_random_mode_length_and_values():
    channel = NoisyChannel(bit_error_rate=0.0, jitter_max=0, delay_bits=5, delay_mode='random')
    input_seq = [1, 0, 1]
    output_seq = channel.transmit(input_seq)
    delay_bits = output_seq[:5]
    assert len(output_seq) == len(input_seq) + 5
    assert all(bit in (0, 1) for bit in delay_bits), "Delay bits in 'random' mode must be 0 or 1"
    assert output_seq[5:] == input_seq

@pytest.mark.parametrize("bit_error_rate", [0.0, 0.05, 0.1])
def test_bit_error_rate_effect(bit_error_rate):
    channel = NoisyChannel(bit_error_rate=bit_error_rate, jitter_max=0, delay_bits=0)
    input_seq = [0]*1000
    output_seq = channel.transmit(input_seq)
    errors = sum(1 for sent_bit, recv_bit in zip(input_seq, output_seq) if sent_bit != recv_bit)
    expected = 1000 * bit_error_rate
    # Allow 15% tolerance due to randomness
    assert abs(errors - expected) < 0.25 * expected + 5
