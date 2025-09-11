import subprocess
import sys

def run_main(args):
    """
    Run the main.py script as a subprocess with given command-line arguments.
    
    This function executes the Python interpreter with main.py and specified args,
    capturing the standard output, error output, and exit code.
    
    Args:
        args (list[str]): List of command-line arguments to pass to main.py.
    
    Returns:
        tuple: (stdout (str), stderr (str), returncode (int)) from the subprocess execution.
    """
    completed = subprocess.run([sys.executable, "main.py"] + args, capture_output=True, text=True)
    return completed.stdout, completed.stderr, completed.returncode

def test_main_default_run():
    """
    Test running main.py with no arguments.
    
    Verifies that the process exits successfully (code 0) and output contains
    expected key phrases indicating full sequence generation and BER reporting.
    """
    stdout, stderr, code = run_main([])
    assert code == 0
    assert "Sent Sequence:" in stdout
    assert "Received Sequence:" in stdout
    assert "Errors Found:" in stdout
    assert "Bit Error Rate (BER):" in stdout
    assert "Errors Exceeded Threshold?" in stdout

def test_main_summary_mode_output():
    """
    Test running main.py with the --summary flag.
    
    Confirms that process exits successfully and outputs a concise summary report
    with PRBS parameters, error counts, and BER values.
    """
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
    """
    Test main.py with PRBS15 polynomial and sequence length of 50.
    
    Asserts that the output includes a Sent Sequence of the exact requested length,
    verifying command-line arguments are processed correctly.
    """
    stdout, stderr, code = run_main(["--poly", "PRBS15", "--length", "50"])
    assert code == 0
    sent_line = next(line for line in stdout.splitlines() if line.startswith("Sent Sequence:"))
    sent_seq = sent_line.split(":")[1].strip()
    assert len(sent_seq) == 50

def test_main_with_bit_error_and_summary():
    """
    Test main.py with a specified bit error rate and summary output.
    
    Checks successful execution and presence of bit error rate and error count in output.
    """
    stdout, stderr, code = run_main(["--bit-error-rate", "0.01", "--summary"])
    assert code == 0
    assert "Bit Error Rate (BER):" in stdout
    assert "Errors Found:" in stdout

def test_main_invalid_argument():
    """
    Test main.py with an invalid polynomial argument.
    
    Verifies the process exits with a non-zero code and output includes error messages,
    ensuring argument validation is enforced.
    """
    stdout, stderr, code = run_main(["--poly", "INVALID"])
    assert code != 0
    assert "error" in stderr.lower()

def test_main_seed_and_delay():
    """
    Test main.py with custom seed and delay parameters.
    
    Confirms successful execution, presence of Sent and Received Sequences,
    and checks that the length of the received sequence accounts for delay bits.
    """
    stdout, stderr, code = run_main(["--seed", "0x7f", "--delay-bits", "5", "--delay-mode", "random"])
    assert code == 0
    assert "Sent Sequence:" in stdout
    assert "Received Sequence:" in stdout
    sent_line = next(line for line in stdout.splitlines() if line.startswith("Sent Sequence:"))
    recv_line = next(line for line in stdout.splitlines() if line.startswith("Received Sequence:"))
    sent_seq = sent_line.split(":")[1].strip()
    recv_seq = recv_line.split(":")[1].strip()
    assert len(recv_seq) == len(sent_seq) + 5
