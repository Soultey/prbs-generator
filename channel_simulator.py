import random

class NoisyChannel:
    """
    Simulates a digital communication channel introducing configurable noise impairments:
    random bit errors (flips), jitter (local random bit reordering), and delay (bit padding).
    
    This is useful for testing the robustness of communication systems such as SERDES links 
    to real-world channel imperfections and timing uncertainties.
    
    Attributes:
        bit_error_rate (float): Probability that any transmitted bit is flipped (0.0 to 1.0).
        jitter_max (int): Maximum size of local jitter window within which bits may be rearranged.
        delay_bits (int): Number of padding bits inserted at the start of the output sequence.
        delay_mode (str): Method of delay bit insertion; either 'zeros' or random bits.
    """

    def __init__(self, bit_error_rate=0.0, jitter_max=0, delay_bits=0, delay_mode="zeros"):
        """
        Initialize the noisy channel with specific noise characteristics.
        
        Args:
            bit_error_rate (float): Probability (0.0 to 1.0) that a bit is flipped.
            jitter_max (int): Maximum size of local jitter window (minimum no jitter).
            delay_bits (int): Number of bits to insert as delay padding at the start.
            delay_mode (str): Padding bit value mode; 'zeros' or 'random' bits.
        """
        self.bit_error_rate = bit_error_rate
        self.jitter_max = jitter_max
        self.delay_bits = delay_bits
        self.delay_mode = delay_mode

    def transmit(self, input_sequence):
        """
        Simulate transmitting a bit sequence through the noisy channel.
        
        This applies noise impairments in the following order:
        1. Random bit errors according to bit_error_rate.
        2. Jitter by randomly shuffling bits within fixed-size windows.
        3. Delay by prepending delay bits per delay_mode.
        
        Args:
            input_sequence (iterable): Sequence of bits (0 or 1) to transmit.
            
        Returns:
            list[int]: Output sequence after noise, jitter, and delay applied.
        """
        # 1. Bit errors: randomly flip bits with specified probability
        sequence = []
        for bit in input_sequence:
            if random.random() < self.bit_error_rate:
                bit = 1 - bit
            sequence.append(bit)

        # 2. Jitter: apply local bit reordering if jitter window > 1
        if self.jitter_max > 1:
            jittered = []
            i = 0
            while i < len(sequence):
                window = sequence[i:i+self.jitter_max]
                random.shuffle(window)
                jittered.extend(window)
                i += self.jitter_max
            sequence = jittered[:len(sequence)]

        # 3. Delay: prepend padding bits according to delay_mode
        if self.delay_bits > 0:
            if self.delay_mode == "random":
                delay = [random.randint(0, 1) for _ in range(self.delay_bits)]
            else:
                delay = [0] * self.delay_bits
            sequence = delay + sequence

        return sequence
