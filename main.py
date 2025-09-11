import argparse
from prbs_generator import PRBSGenerator
from channel_simulator import NoisyChannel
from bit_error_rate import BERChecker


def main():
    """
    Main function to perform SERDES characterization by generating
    a Pseudo-Random Binary Sequence (PRBS), transmitting it through a
    simulated noisy channel, and calculating Bit Error Rate (BER).

    Supports command-line arguments for flexibility in configuring
    the PRBS polynomial, channel noise characteristics, delay, and output.

    Workflow:
    1. Parse command-line arguments using argparse.
    2. Generate a PRBS sequence based on user parameters.
    3. Simulate channel impairments including bit errors, jitter, and delay.
    4. Compute BER by comparing transmitted and received sequences.
    5. Output detailed or summary results to the console.

    Command-line options:
    --poly: PRBS polynomial type (default: PRBS7)
    --seed: Initial seed value for PRBS generation, accepts hex (default: 0x7F)
    --length: Length of PRBS sequence to generate (default: 100)
    --bit-error-rate: Bit error rate to simulate in channel [0.0 - 1.0] (default: 0.0)
    --jitter-max: Maximum jitter window size (default: 1)
    --delay-bits: Number of delay bits to insert at start (default: 0)
    --delay-mode: Padding mode for delay bits, 'zeros' or 'random' (default: 'zeros')
    --error-threshold: Maximum allowable bit errors before flagging (default: 0)
    --summary: Flag to print concise summary instead of full sequences

    Example usage:
    python main.py --poly PRBS15 --length 500 --bit-error-rate 0.01 --summary
    """

    # Set up command-line argument parser with detailed help messages
    parser = argparse.ArgumentParser(
        description="SERDES Characterization: PRBS Generator, Channel Simulation, and BER Analysis"
    )
    parser.add_argument('--poly', type=str, default='PRBS7',
                        choices=['PRBS7', 'PRBS9', 'PRBS15', 'PRBS23'],
                        help='PRBS polynomial type')
    parser.add_argument('--seed', type=lambda x: int(x, 0), default=0x7F,
                        help='Initial LFSR seed (e.g., 0x7F)')
    parser.add_argument('--length', type=int, default=100,
                        help='Length of PRBS sequence')
    parser.add_argument('--bit-error-rate', type=float, default=0.0,
                        help='Bit error rate for noisy channel (range: 0.0 to 1.0)')
    parser.add_argument('--jitter-max', type=int, default=1,
                        help='Maximum jitter window size')
    parser.add_argument('--delay-bits', type=int, default=0,
                        help='Number of bits to delay at start of sequence')
    parser.add_argument('--delay-mode', type=str, default='zeros', choices=['zeros', 'random'],
                        help='Mode for delay padding bits')
    parser.add_argument('--error-threshold', type=int, default=0,
                        help='Threshold of maximum allowed bit errors before flagging')
    parser.add_argument('--summary', action='store_true',
                        help='Display summary only without full bit sequences')

    args = parser.parse_args()

    # Generate the PRBS sequence with given parameters
    prbs_gen = PRBSGenerator(poly_type=args.poly, seed=args.seed, length=args.length)
    sent_sequence = list(prbs_gen.generate())

    # Simulate transmission through noisy channel with impairments
    channel = NoisyChannel(bit_error_rate=args.bit_error_rate,
                           jitter_max=args.jitter_max,
                           delay_bits=args.delay_bits,
                           delay_mode=args.delay_mode)
    received_sequence = channel.transmit(sent_sequence)

    # Compute Bit Error Rate by comparing sent and received sequences
    ber_checker = BERChecker(error_threshold=args.error_threshold)
    ber_checker.compare(sent_sequence, received_sequence)

    # Print output based on user’s choice of summary or detailed view
    if args.summary:
        print(f"PRBS Type: {args.poly}")
        print(f"Seed: {hex(args.seed)}")
        print(f"Sequence Length: {args.length}")
        print(f"Channel Bit Error Rate: {args.bit_error_rate}")
        print(f"Jitter Max: {args.jitter_max}")
        print(f"Delay Bits: {args.delay_bits} (Mode: {args.delay_mode})")
        print(f"Errors Found: {ber_checker.error_count}")
        print(f"Bit Error Rate (BER): {ber_checker.get_ber():.6f}")
        print(f"Errors Exceeded Threshold? {ber_checker.has_errors_exceeded()}")
    else:
        print("Sent Sequence:    ", ''.join(str(b) for b in sent_sequence))
        print("Received Sequence:", ''.join(str(b) for b in received_sequence))
        print(f"Errors Found: {ber_checker.error_count}")
        print(f"Bit Error Rate (BER): {ber_checker.get_ber():.6f}")
        print(f"Errors Exceeded Threshold? {ber_checker.has_errors_exceeded()}")


if __name__ == "__main__":
    main()
