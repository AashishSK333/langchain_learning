from pathlib import Path
from dotenv import dotenv_values


def main():
    print("Hello from langchain-course-2!")

    # Load and print dotenv from workspace level
    workspace_root = Path(__file__).parent.parent
    dotenv_path = workspace_root / ".env"

    if dotenv_path.exists():
        env_vars = dotenv_values(dotenv_path)
        print(f"\nDotenv file found at: {dotenv_path}")
        print("Environment variables:")
        for key, value in env_vars.items():
            print(f"  {key}={value}")
    else:
        print(f"\nNo .env file found at workspace level: {dotenv_path}")


if __name__ == "__main__":
    main()
