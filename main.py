import argparse
from prbs_generator import PRBSGenerator
from channel_simulator import NoisyChannel
from bit_error_rate import BERChecker

def main():
    parser = argparse.ArgumentParser(
        description="SERDES Characterization: PRBS Generator, Channel Simulation, and BER Analysis"
    )
    parser.add_argument('--poly', type=str, default='PRBS7',
                        choices=['PRBS7', 'PRBS9', 'PRBS15', 'PRBS23'],
                        help='PRBS polynomial type')
    parser.add_argument('--seed', type=lambda x: int(x, 0), default=0x7F,
                        help='Initial LFSR seed, e.g. 0x7F')
    parser.add_argument('--length', type=int, default=100,
                        help='Length of PRBS sequence')
    parser.add_argument('--bit-error-rate', type=float, default=0.0,
                        help='Bit error rate for noisy channel (0.0 to 1.0)')
    parser.add_argument('--jitter-max', type=int, default=1,
                        help='Maximum jitter window size')
    parser.add_argument('--delay-bits', type=int, default=0,
                        help='Number of bits delay to insert at start of sequence')
    parser.add_argument('--delay-mode', type=str, default='zeros', choices=['zeros', 'random'],
                        help='Delay padding mode')
    parser.add_argument('--error-threshold', type=int, default=0,
                        help='Max bit errors allowed before flagging')
    parser.add_argument('--summary', action='store_true',
                        help='Show summary only without full patterns')

    args = parser.parse_args()

    # Generate PRBS sequence
    prbs_gen = PRBSGenerator(poly_type=args.poly, seed=args.seed, length=args.length)
    sent_sequence = list(prbs_gen.generate())

    # Transmit through noisy channel
    channel = NoisyChannel(bit_error_rate=args.bit_error_rate,
                           jitter_max=args.jitter_max,
                           delay_bits=args.delay_bits,
                           delay_mode=args.delay_mode)
    received_sequence = channel.transmit(sent_sequence)

    # Compare and calculate BER
    ber_checker = BERChecker(error_threshold=args.error_threshold)
    ber_checker.compare(sent_sequence, received_sequence)

    # Output results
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
