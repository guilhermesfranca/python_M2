import sys
import os
import site


def outside() -> None:
    print("MATRIX STATUS: You're still plugged in\n")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected\n")
    print("WARNING: You're in the global environment!")
    print("The machines can see everything you install.\n")
    print(
        "To enter the construct, run:\n"
        "python -m venv matrix_venv\n"
        "source matrix_env/bin/activate # On Unix\n"
        "matrix_env\\Scripts\\activate # On Windows\n"
    )
    print("Then run this program again.")


def inside() -> None:
    nome_venv = os.path.basename(sys.prefix)
    path = sys.prefix
    print("MATRIX STATUS: Welcome to the construct\n")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {nome_venv}")
    print(f"Environment Path: {path}\n")
    print("SUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting\n"
          "the global system\n")
    print("Package installation path:")
    for caminho in site.getsitepackages():
        print(caminho)


def main() -> None:
    if sys.prefix != sys.base_prefix:
        inside()
    else:
        outside()


if __name__ == "__main__":
    main()
