import argparse
import sys
from src import __version__

def build_parser():
    parser = argparse.ArgumentParser(description="Protocol Buffers (.proto) syntax validator, tag conflict detector & style enforcer")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--input", "-i", type=str, help="Path to input target")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()
    print(f"[grpc-proto-linter] v{__version__} ready.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
