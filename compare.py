from github_api import get_user, get_repositories
from analyzer import analyze


def compare_users(username1, username2):

    user1 = get_user(username1)
    repos1 = get_repositories(username1)
    stats1 = analyze(user1, repos1)

    user2 = get_user(username2)
    repos2 = get_repositories(username2)
    stats2 = analyze(user2, repos2)

    print("\n" + "=" * 60)
    print("               DevDNA Compare")
    print("=" * 60)

    print(f"{'Metric':<20}{username1:<18}{username2}")

    print("-" * 60)

    print(f"{'Followers':<20}{user1['followers']:<18}{user2['followers']}")
    print(f"{'Repositories':<20}{user1['public_repos']:<18}{user2['public_repos']}")
    print(f"{'Stars':<20}{stats1['total_stars']:<18}{stats2['total_stars']}")
    print(f"{'Forks':<20}{stats1['total_forks']:<18}{stats2['total_forks']}")
    print(f"{'Language':<20}{stats1['favorite_language']:<18}{stats2['favorite_language']}")
    print(f"{'Level':<20}{stats1['level']:<18}{stats2['level']}")
    print(f"{'Dev Score':<20}{stats1['dev_score']:<18}{stats2['dev_score']}")

    print("=" * 60)

    if stats1["dev_score"] > stats2["dev_score"]:
        winner = username1
    elif stats2["dev_score"] > stats1["dev_score"]:
        winner = username2
    else:
        winner = "Draw"

    print(f"\n🏆 Winner : {winner}")