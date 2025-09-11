class PRBSGenerator:
    """
    Generate a pseudo-random binary sequence using a configurable LFSR.
    """

    POLYNOMIAL_TAPS = {
        'PRBS7': [6, 5],    # x^7 + x^6 + 1
        'PRBS9': [8, 4],    # x^9 + x^5 + 1
        'PRBS15': [14, 13], # x^15 + x^14 + 1
        'PRBS23': [22, 17], # x^23 + x^18 + 1
    }

    def __init__(self, poly_type='PRBS7', seed=0x7F, length=100):
        if poly_type not in self.POLYNOMIAL_TAPS:
            raise ValueError(f"Unsupported polynomial type: {poly_type}")
        self.taps = self.POLYNOMIAL_TAPS[poly_type]
        self.length = length
        self.seed = seed
        self.lfsr_reg = seed & ((1 << (max(self.taps) + 1)) - 1)

    def generate(self):
        for _ in range(self.length):
            feedback_bit = 0
            for tap in self.taps:
                feedback_bit ^= (self.lfsr_reg >> tap) & 1
            self.lfsr_reg = ((self.lfsr_reg << 1) | feedback_bit) & ((1 << (max(self.taps) + 1)) - 1)
            output_bit = (self.lfsr_reg >> max(self.taps)) & 1
            yield output_bit

    def reset(self, seed):
        self.seed = seed
        self.lfsr_reg = seed & ((1 << (max(self.taps) + 1)) - 1)


# Optional test block for quick checking (you can keep or remove)
# if __name__ == "__main__":
#     prbs = PRBSGenerator(poly_type='PRBS7', seed=0x7F, length=20)
#     print(list(prbs.generate()))
