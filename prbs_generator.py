class PRBSGenerator:
    """
    Generate a Pseudo-Random Binary Sequence (PRBS) using a Linear Feedback Shift Register (LFSR).
    
    This class supports multiple standard PRBS polynomial configurations typically used 
    in communication system testing (e.g., SERDES characterization).
    
    Attributes:
        POLYNOMIAL_TAPS (dict): Dictionary mapping PRBS types to their LFSR tap positions.
        taps (list[int]): Tap positions for the configured PRBS polynomial.
        length (int): Number of bits to generate in the sequence.
        seed (int): Initial seed value for the LFSR register.
        lfsr_reg (int): Current state of the LFSR register.
    """

    POLYNOMIAL_TAPS = {
        'PRBS7': [6, 5],    # Polynomial x^7 + x^6 + 1
        'PRBS9': [8, 4],    # Polynomial x^9 + x^5 + 1
        'PRBS15': [14, 13], # Polynomial x^15 + x^14 + 1
        'PRBS23': [22, 17], # Polynomial x^23 + x^18 + 1
    }

    def __init__(self, poly_type='PRBS7', seed=0x7F, length=100):
        """
        Initialize the PRBS generator with specified polynomial, seed, and output length.

        Args:
            poly_type (str): Polynomial type key (one of 'PRBS7', 'PRBS9', 'PRBS15', 'PRBS23').
            seed (int): Initial LFSR seed value. Should fit within register width.
            length (int): Number of bits to generate in the sequence.
        
        Raises:
            ValueError: If an unsupported polynomial type is specified.
        """
        if poly_type not in self.POLYNOMIAL_TAPS:
            raise ValueError(f"Unsupported polynomial type: {poly_type}")
        self.taps = self.POLYNOMIAL_TAPS[poly_type]
        self.length = length
        self.seed = seed
        # Mask seed to register width based on highest tap position
        self.lfsr_reg = seed & ((1 << (max(self.taps) + 1)) - 1)

    def generate(self):
        """
        Generate the PRBS sequence as a generator of bits (0 or 1).

        Yields:
            int: Next bit in the PRBS sequence.
        
        Process:
            Applies the LFSR feedback function shifting the register each iteration
            and computing the output bit based on the highest bit.
        """
        for _ in range(self.length):
            feedback_bit = 0
            # XOR all tapped bits for feedback
            for tap in self.taps:
                feedback_bit ^= (self.lfsr_reg >> tap) & 1
            # Shift left, insert feedback bit, mask to register width
            self.lfsr_reg = ((self.lfsr_reg << 1) | feedback_bit) & ((1 << (max(self.taps) + 1)) - 1)
            # Output bit is the highest bit of LFSR register
            output_bit = (self.lfsr_reg >> max(self.taps)) & 1
            yield output_bit

    def reset(self, seed):
        """
        Reset the LFSR register to a new seed and update internal state.

        Args:
            seed (int): New seed value to initialize the LFSR register.
        """
        self.seed = seed
        self.lfsr_reg = seed & ((1 << (max(self.taps) + 1)) - 1)
