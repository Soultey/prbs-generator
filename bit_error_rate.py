class BERChecker:
    """
    Class to compare two bit sequences, calculate bit error count and rate,
    and check against an error threshold.
    """

    def __init__(self, error_threshold=0):
        """
        Initialize BERChecker with a threshold on allowable bit errors.

        Args:
            error_threshold (int): Maximum allowable bit errors before flagging.
        """
        self.error_threshold = error_threshold
        self.error_count = 0
        self.total_bits = 0

    def compare(self, sent_sequence, received_sequence):
        """
        Compare two bit sequences to count errors.

        Args:
            sent_sequence (list): Original transmitted bit sequence (list of 0/1).
            received_sequence (list): Received bit sequence to compare.

        Side Effects:
            Updates error_count and total_bits attributes.
        """
        self.error_count = 0
        self.total_bits = min(len(sent_sequence), len(received_sequence))
        for i in range(self.total_bits):
            if sent_sequence[i] != received_sequence[i]:
                self.error_count += 1

    def get_ber(self):
        """
        Calculate and return the bit error rate (BER).

        Returns:
            float: BER as errors divided by total bits compared.
        """
        if self.total_bits == 0:
            return 0
        return self.error_count / self.total_bits

    def has_errors_exceeded(self):
        """
        Check if error count exceeds the configured threshold.

        Returns:
            bool: True if errors exceed threshold, False otherwise.
        """
        return self.error_count > self.error_threshold


# Example usage test block
# if __name__ == "__main__":
#     sent = [1, 0, 1, 1, 0, 1, 0, 0]
#     received = [1, 1, 1, 0, 0, 1, 1, 0]
#     checker = BERChecker(error_threshold=1)
#     checker.compare(sent, received)
#     print(f"Errors: {checker.error_count}")
#     print(f"BER: {checker.get_ber():.4f}")
#     print(f"Errors exceeded threshold? {checker.has_errors_exceeded()}")
