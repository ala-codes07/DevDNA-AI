"""
DevDNA AI

GitHub Profile Analyzer

Author: <Ala.codes>
Version: 3.0
"""


from github_api import get_user, get_repositories
from analyzer import analyze
from report import print_report
from compare import compare_users


def analyze_mode():
    """Analyze a single GitHub profile."""

    username = input("\nGitHub Username: ").strip()

    user = get_user(username)
    repos = get_repositories(username)

    stats = analyze(user, repos)

    print_report(user, stats)


def compare_mode():
    """Compare two GitHub users."""

    username1 = input("\nFirst Username: ").strip()
    username2 = input("Second Username: ").strip()

    compare_users(username1, username2)


def show_menu():
    """Display the main menu."""

    print("\n" + "=" * 45)
    print("            🚀 DevDNA V3")
    print("=" * 45)

    print("1. Analyze GitHub User")
    print("2. Compare Two Users")
    print("0. Exit")


def main():

    while True:

        show_menu()

        choice = input("\nChoose an option: ").strip()

        if choice == "1":

            try:
                analyze_mode()

            except Exception as error:
                print(f"\n❌ {error}")

        elif choice == "2":

            try:
                compare_mode()

            except Exception as error:
                print(f"\n❌ {error}")

        elif choice == "0":

            print("\n👋 Thanks for using DevDNA.")
            break

        else:

            print("\n❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()