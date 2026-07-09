import argparse
import subprocess
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="Create an Alembic migration.")
    parser.add_argument("message", help="Migration message")
    args = parser.parse_args()

    subprocess.run(  # noqa: S603
        [sys.executable, "-m", "alembic", "revision", "--autogenerate", "-m", args.message],
        check=True,
    )


if __name__ == "__main__":
    main()
