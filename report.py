def print_report(user, stats):

    print("\n" + "=" * 60)
    print("                🚀 DevDNA AI Report")
    print("=" * 60)

    print("\n👤 Developer Information")
    print("-" * 60)

    print(f"Name               : {user['name']}")
    print(f"Username           : {user['login']}")
    print(f"Followers          : {user['followers']}")
    print(f"Following          : {user['following']}")
    print(f"Public Repositories: {user['public_repos']}")
    print(f"Bio                : {user['bio']}")

    print("\n📊 Statistics")
    print("-" * 60)

    print(f"Favorite Language  : {stats['favorite_language']}")
    print(f"Primary Interest   : {stats['interest']}")
    print(f"Top Repository     : {stats['top_repo']}")
    print(f"Top Repo Stars     : {stats['top_repo_stars']}")

    print(f"Total Stars        : {stats['total_stars']}")
    print(f"Total Forks        : {stats['total_forks']}")
    print(f"Average Stars      : {stats['average_stars']}")

    print("\n🏆 Developer Score")
    print("-" * 60)

    print(f"Developer Level    : {stats['level']}")
    print(f"Dev Score          : {stats['dev_score']}")
    print(f"Profile Score      : {stats['profile_score']}/100")
    print(f"Grade              : {stats['grade']}")

    print("\n💻 Programming Languages")
    print("-" * 60)

    for language, count in stats["languages"].items():
        print(f"{language:<20} {count}")

    print("\n📚 Learning Path")
    print("-" * 60)

    for item in stats["learning_path"]:
        print(f"✔ {item}")

    print("\n💪 Strengths")
    print("-" * 60)

    for item in stats["strengths"]:
        print(f"✅ {item}")

    print("\n⚠ Weaknesses")
    print("-" * 60)

    for item in stats["weaknesses"]:
        print(f"• {item}")

    print("\n⭐ Top Repositories")
    print("-" * 60)

    for repo in stats["repos_sorted"]:

        print(
            f"{repo['name']:<30}"
            f"⭐ {repo['stargazers_count']:<8}"
            f"🍴 {repo['forks_count']}"
        )

    print("\n🤖 DevDNA AI Summary")
    print("-" * 60)

    print(stats["summary"])

    print("\n" + "=" * 60)

print("\nThank you for using DevDNA ❤️")
print("=" * 60)