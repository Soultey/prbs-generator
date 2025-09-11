import subprocess
import sys

def run_main(args):
    completed = subprocess.run([sys.executable, "main.py"] + args, capture_output=True, text=True)
    return completed.stdout, completed.stderr, completed.returncode

def test_main_default_run():
    stdout, stderr, code = run_main([])
    assert code == 0
    assert "Sent Sequence:" in stdout
    assert "Received Sequence:" in stdout
    assert "Errors Found:" in stdout
    assert "Bit Error Rate (BER):" in stdout
    assert "Errors Exceeded Threshold?" in stdout

def test_main_summary_mode_output():
    stdout, stderr, code = run_main(["--summary"])
    assert code == 0
    assert "PRBS Type:" in stdout
    assert "Seed:" in stdout
    assert "Sequence Length:" in stdout
    assert "Channel Bit Error Rate:" in stdout
    assert "Errors Found:" in stdout
    assert "Bit Error Rate (BER):" in stdout
    assert "Errors Exceeded Threshold?" in stdout

def test_main_with_prbs15_length_50():
    stdout, stderr, code = run_main(["--poly", "PRBS15", "--length", "50"])
    assert code == 0
    # Check length of Sent Sequence is 50 when detailed print mode
    sent_line = next(line for line in stdout.splitlines() if line.startswith("Sent Sequence:"))
    sent_seq = sent_line.split(":")[1].strip()
    assert len(sent_seq) == 50

def test_main_with_bit_error_and_summary():
    stdout, stderr, code = run_main(["--bit-error-rate", "0.01", "--summary"])
    assert code == 0
    assert "Bit Error Rate (BER):" in stdout
    assert "Errors Found:" in stdout

def test_main_invalid_argument():
    stdout, stderr, code = run_main(["--poly", "INVALID"])
    assert code != 0
    # argparse error message usually goes to stderr
    assert "error" in stderr.lower()

def test_main_seed_and_delay():
    stdout, stderr, code = run_main(["--seed", "0x7f", "--delay-bits", "5", "--delay-mode", "random"])
    assert code == 0
    assert "Sent Sequence:" in stdout
    assert "Received Sequence:" in stdout
    sent_line = next(line for line in stdout.splitlines() if line.startswith("Sent Sequence:"))
    recv_line = next(line for line in stdout.splitlines() if line.startswith("Received Sequence:"))
    sent_seq = sent_line.split(":")[1].strip()
    recv_seq = recv_line.split(":")[1].strip()
    # Received length greater than sent length due to delay insertion
    assert len(recv_seq) == len(sent_seq) + 5
