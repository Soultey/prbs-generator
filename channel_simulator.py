import random

class NoisyChannel:
    """
    Simulates a transmission channel with configurable noise: random bit errors,
    jitter (random bit reordering), and delay (fixed zeros/random bits inserted).
    """

    def __init__(self, bit_error_rate=0.0, jitter_max=0, delay_bits=0, delay_mode="zeros"):
        """
        Args:
            bit_error_rate (float): Probability (0.0 to 1.0) a bit is flipped.
            jitter_max (int): Maximum window size of local jitter (bit swaps).
            delay_bits (int): Number of bits to add as delay.
            delay_mode (str): 'zeros' or 'random' bits for delay padding.
        """
        self.bit_error_rate = bit_error_rate
        self.jitter_max = jitter_max
        self.delay_bits = delay_bits
        self.delay_mode = delay_mode

    def transmit(self, input_sequence):
        """
        Simulate passing a bit sequence through the noisy channel.

        Args:
            input_sequence (list/int/iterable): Sequence of bits (0 or 1).
        Returns:
            list: Output sequence with noise, jitter, and delay applied.
        """
        # 1. Bit errors: flip bits by probability
        sequence = []
        for bit in input_sequence:
            if random.random() < self.bit_error_rate:
                bit = 1 - bit  # flip
            sequence.append(bit)

        # 2. Jitter: randomly swap local bits in the window of size jitter_max
        if self.jitter_max > 1:
            jittered = []
            i = 0
            while i < len(sequence):
                window = sequence[i:i+self.jitter_max]
                random.shuffle(window)
                jittered.extend(window)
                i += self.jitter_max
            sequence = jittered[:len(sequence)]

        # 3. Delay: pad at start or end
        if self.delay_bits > 0:
            if self.delay_mode == "random":
                delay = [random.randint(0, 1) for _ in range(self.delay_bits)]
            else:
                delay = [0 for _ in range(self.delay_bits)]
            # For this example: pad delay bits at START
            sequence = delay + sequence

        return sequence

# Example usage
# if __name__ == "__main__":
#     from prbs_generator import PRBSGenerator

#     prbs = PRBSGenerator(poly_type='PRBS7', seed=0x7F, length=20)
#     original_seq = list(prbs.generate())
#     print("Original: ", original_seq)

#     channel = NoisyChannel(bit_error_rate=0.1, jitter_max=3, delay_bits=5, delay_mode="random")
#     received_seq = channel.transmit(original_seq)
#     print("Received: ", received_seq)
