class PRBSGenerator:
    # Dictionary mapping polynomial names to their tap positions (1-based)
    # For example, PRBS7: taps at bits 7 and 6 means XOR bits at positions 6 and 5 (0-based index)
    POLYNOMIAL_TAPS = {
        'PRBS7': [6, 5],    #x^7 + X^6 + 1 
        'PRBS9': [8, 4],    #x^9 + X^5 + 1
        'PRBS15': [14, 13], #x^15 + x^14 + 1
        'PRBS23': [22, 17], #x^23 + x^18 + 1
    }

    def __init__(self, poly_type='PRBS7', seed=0x7F, length=100):
        if poly_type not in self.POLYNOMIAL_TAPS:
            raise ValueError(f"Unsupported polynomial type: {poly_type}")
        self.taps = self.POLYNOMIAL_TAPS[poly_type]
        self.length = length
        self.seed = seed
        self.lfsr_reg = seed & ((1 << max(self.taps)+1) - 1)  # Mask to register size

    def generate(self):
        for _ in range(self.length): #check what this means next
            # XOR all tap bits to get the feedback bit
            feedback_bit = 0
            for tap in self.taps:
                feedback_bit ^= (self.lfsr_reg >> tap) & 1

            # Shift register left by 1, insert feedback_bit at LSB
            self.lfsr_reg = ((self.lfsr_reg << 1) | feedback_bit) & ((1 << (max(self.taps)+1)) - 1)

            # Output the MSB (or any chosen bit) as the PRBS bit, here choose MSB
            output_bit = (self.lfsr_reg >> max(self.taps)) & 1
            yield output_bit

    def reset(self, seed):
        self.seed = seed
        self.lfsr_reg = seed & ((1 << max(self.taps)+1) - 1)

# test blcok to see the sequence generated to the terminal
if __name__ == "__main__":
    prbs = PRBSGenerator(poly_type='PRBS7', seed=0x7F, length=20)
    print(list(prbs.generate()))
