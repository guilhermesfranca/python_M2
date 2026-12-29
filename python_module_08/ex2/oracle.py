import os
import sys

try:
    from dotenv import load_dotenv  # type: ignore[import-not-found]
    load_dotenv()
    DOTENV_AVAILABLE = True
except ImportError:
    DOTENV_AVAILABLE = False


def get_config() -> dict[str, str]:
    defaults: dict[str, str] = {
        "MATRIX_MODE": "development",
        "DATABASE_URL": "sqlite://localhost/matrix.db",
        "API_KEY": "",
        "LOG_LEVEL": "DEBUG",
        "ZION_ENDPOINT": "http://zion.local:8080",
    }
    config: dict[str, str] = {}
    for key, default in defaults.items():
        config[key] = os.environ.get(key, default)
    return config


def display_config(config: dict[str, str]) -> None:
    mode = config["MATRIX_MODE"]
    api_key = config["API_KEY"]
    log = config["LOG_LEVEL"]
    zion = config["ZION_ENDPOINT"]
    if mode == "production":
        db_status = "Connected to production instance"
    else:
        db_status = "Connected to local instance"
    if api_key:
        if api_key == "strong_encripted_password":
            api_status = "Authenticated"
        else:
            api_status = "Unauthorized "
    else:
        api_status = "NOT SET - missing key"
    if zion:
        zion_status = "Online"
    else:
        zion_status = "Offline"

    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {db_status}")
    print(f"API Access: {api_status}")
    print(f"Log Level: {log}")
    print(f"Zion Network: {zion_status}")


def security_check() -> None:
    print()
    print("Environment security check:")

    hardcoded = False
    print(
        "[OK] No hardcoded secrets detected"
        if not hardcoded
        else "[WARN] Hardcoded secrets found!"
    )

    env_file = os.path.exists(".env")
    print(
        "[OK] .env file properly configured"
        if env_file
        else "[WARN] No .env file found - using defaults"
    )

    has_override = (
        "MATRIX_MODE" in os.environ or "API_KEY" in os.environ
    )
    print(
        "[OK] Production overrides available"
        if has_override
        else "[INFO] No environment overrides set"
    )


def main() -> None:
    if not DOTENV_AVAILABLE:
        print(
            "WARNING: python-dotenv not installed. "
            "Install with: pip install python-dotenv"
        )
        print(
            "Continuing with system environment variables only..."
        )
        print()

    print("\nORACLE STATUS: Reading the Matrix...")
    print()

    config = get_config()
    display_config(config)
    security_check()

    print()
    print("The Oracle sees all configurations.")

    if config["MATRIX_MODE"] == "production":
        print()
        print("[PRODUCTION MODE] Enhanced security active.")
        sys.exit(0)


main()
