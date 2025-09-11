class BERChecker:
    """
    Compare two bit sequences to calculate bit error count and bit error rate (BER),
    and determine whether the error count exceeds a configured threshold.

    This class is useful for validating communication link integrity by quantifying
    received bit errors relative to the original transmitted data.
    
    Attributes:
        error_threshold (int): Maximum allowable bit errors before flagging.
        error_count (int): Number of bit errors found in the last comparison.
        total_bits (int): Number of bits compared in the last comparison.
    """

    def __init__(self, error_threshold=0):
        """
        Initialize BERChecker with an error threshold.
        
        Args:
            error_threshold (int): Maximum allowed bit errors before flagging.
                                   Default is 0, which means any error is flagged.
        """
        self.error_threshold = error_threshold
        self.error_count = 0
        self.total_bits = 0

    def compare(self, sent_sequence, received_sequence):
        """
        Compare two bit sequences to count bit errors.
        
        The comparison considers sequences up to the length of the shorter one,
        ignoring any excess bits in the longer sequence.
        
        Args:
            sent_sequence (list[int]): The original bit sequence transmitted.
            received_sequence (list[int]): The received bit sequence to compare.
        
        Side Effects:
            Updates internal attributes:
              - error_count: number of differing bits.
              - total_bits: number of bits compared.
        """
        self.error_count = 0
        self.total_bits = min(len(sent_sequence), len(received_sequence))
        for i in range(self.total_bits):
            if sent_sequence[i] != received_sequence[i]:
                self.error_count += 1

    def get_ber(self):
        """
        Calculate and return the bit error rate (BER) from the last comparison.

        Returns:
            float: Bit error rate as the ratio of error_count to total_bits.
                   Returns 0 if no bits were compared.
        """
        if self.total_bits == 0:
            return 0.0
        return self.error_count / self.total_bits

    def has_errors_exceeded(self):
        """
        Check whether the number of bit errors exceeds the configured threshold.

        Returns:
            bool: True if error_count is greater than error_threshold, else False.
        """
        return self.error_count > self.error_threshold

