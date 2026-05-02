import sys

from taskhub_cli import main as run_cli
from taskhub_gui import run_gui


def main():
    if len(sys.argv) == 1 or sys.argv[1].lower() == "gui":
        run_gui()
        return

    run_cli()


if __name__ == "__main__":
    main()
