import sys
import importlib


def check_dependencies() -> dict[str, str]:
    packages = ["pandas", "numpy", "matplotlib"]
    available: dict[str, str] = {}
    print("Checking dependencies:")
    for pac in packages:
        try:
            mod = importlib.import_module(pac)
            version = getattr(mod, "__version__", "unknown")
            labels = {
                "pandas": "Data manipulation ready",
                "numpy": "Numerical computation ready",
                "matplotlib": "Visualiztion ready"
            }
            print(f"[OK] {pac} ({version}) - {labels[pac]}")
            available[pac] = version
        except ImportError:
            print(f"[MISSING] {pac} - not installed")
            print(f"  pip:    pip install {pac}")
            print(f"  poetry: poetry add {pac}")
    return available


def show_pip_poetry() -> None:
    print("\nDependency management comparison:")
    print("  pip:  uses requirements.txt")
    print("          pip install -r requirements.txt")
    print("  Poetry: uses pyproject.toml")
    print("          poetry install")
    print("  Poetry locks exact versions in poetry.lock")
    print("  pip-compile can do similiar with pip-tools")


def analyze(available: dict[str, str]) -> None:
    if (
        "numpy" not in available
        or "pandas" not in available
        or "matplotlib" not in available
    ):
        print("Cannot run analysis: missing dependencies.")
        sys.exit(1)

    import numpy as np  # type: ignore[import-not-found]
    import pandas as pd  # type: ignore[import-untyped]

    print("\nAnalyzing Matrix data...")
    data = np.random.randn(1000)
    print(f"Processing {len(data)} data points...")

    df = pd.DataFrame({
        "value": data,
        "index": np.arange(len(data)),
    })

    print(f"Mean: {df['value'].mean():.4f}")
    print(f"Std:  {df['value'].std():.4f}")
    print(f"Min:  {df['value'].min():.4f}")
    print(f"Max:  {df['value'].max():.4f}")

    import matplotlib  # type: ignore[import-not-found]
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # type: ignore[import-not-found]
    print("Generating visualization...")
    fig, ax = plt.subplots()
    ax.plot(df["index"], df["value"], linewidth=0.5)
    ax.set_title("Matrix Data Stream")
    ax.set_xlabel("Event")
    ax.set_ylabel("Value")
    fig.savefig("matrix_analysis.png")
    plt.close(fig)
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    print("LOADING STATUS: Loading programs...\n")
    available = check_dependencies()
    show_pip_poetry()
    analyze(available)


if __name__ == "__main__":
    main()
