def calculate_languages(repos):
    """Count programming languages."""

    languages = {}

    for repo in repos:

        language = repo.get("language")

        if language is None:
            continue

        languages[language] = languages.get(language, 0) + 1

    return languages


def total_stars(repos):
    """Return total stars."""

    return sum(
        repo.get("stargazers_count", 0)
        for repo in repos
    )


def total_forks(repos):
    """Return total forks."""

    return sum(
        repo.get("forks_count", 0)
        for repo in repos
    )


def favorite_language(languages):
    """Return most used language."""

    if not languages:
        return "Unknown"

    return max(
        languages,
        key=languages.get
    )


def calculate_dev_score(user, stars, forks):
    """Calculate DevDNA score."""

    return (
        user.get("followers", 0) * 2 +
        stars * 5 +
        forks * 2 +
        user.get("public_repos", 0) * 10
    )


def calculate_profile_score(user, stars, forks, languages):
    """Calculate profile score (0-100)."""

    score = 0

    score += min(user.get("followers", 0) / 100, 20)

    score += min(stars / 1000 * 30, 30)

    score += min(forks / 300 * 20, 20)

    score += min(user.get("public_repos", 0) / 50 * 15, 15)

    score += min(len(languages) * 3, 15)

    return round(score)


def get_grade(score):

    if score >= 90:
        return "A+"

    if score >= 80:
        return "A"

    if score >= 70:
        return "B+"

    if score >= 60:
        return "B"

    return "C"


def get_level(score):

    if score < 5000:
        return "Beginner 🌱"

    elif score < 50000:
        return "Intermediate 🚀"

    elif score < 500000:
        return "Advanced 🔥"

    return "Elite 🏆"


def detect_interest(language):
    """Detect developer's primary field."""

    mapping = {

        "Python": "Artificial Intelligence",

        "Jupyter Notebook": "Data Science",

        "C": "Systems Programming",

        "C++": "Systems Programming",

        "Rust": "Systems Programming",

        "Go": "Cloud Computing",

        "JavaScript": "Frontend Development",

        "TypeScript": "Frontend Development",

        "Java": "Backend Development",

        "Kotlin": "Android Development",

        "Swift": "iOS Development"

    }

    return mapping.get(
        language,
        "General Software Development"
    )


def learning_path(interest):
    """Suggest next learning path."""

    paths = {

        "Artificial Intelligence": [

            "NumPy",

            "Pandas",

            "Scikit-learn",

            "PyTorch",

            "FastAPI"

        ],

        "Frontend Development": [

            "React",

            "Next.js",

            "Docker",

            "CI/CD"

        ],

        "Backend Development": [

            "FastAPI",

            "Docker",

            "PostgreSQL",

            "Redis"

        ],

        "Systems Programming": [

            "Operating Systems",

            "Linux Kernel",

            "Networking",

            "Rust"

        ],

        "Cloud Computing": [

            "Docker",

            "Kubernetes",

            "AWS",

            "Terraform"

        ],

        "Data Science": [

            "Statistics",

            "Machine Learning",

            "SQL",

            "Visualization"

        ]

    }

    return paths.get(
        interest,
        [
            "Git",
            "Docker",
            "SQL"
        ]
    )


def analyze_strengths(user, stars, forks, languages):
    """Analyze strengths and weaknesses."""

    strengths = []

    weaknesses = []

    if stars >= 1000:
        strengths.append("Strong Open Source Impact")
    else:
        weaknesses.append("Increase project popularity")

    if user.get("followers", 0) >= 1000:
        strengths.append("Strong Community Influence")
    else:
        weaknesses.append("Grow GitHub audience")
    if len(languages) >= 3:
        strengths.append("Good Language Diversity")
    else:
        weaknesses.append("Learn more programming languages")

    if forks >= 100:
        strengths.append("Community Collaboration")
    else:
        weaknesses.append("Encourage more contributions")

    return strengths, weaknesses


def ai_summary(level, interest, score):

    return (
        f"This developer is currently at the {level} level. "
        f"The strongest area is {interest}. "
        f"The overall GitHub profile quality is {score}/100."
    )   

def analyze(user, repos):
    """Analyze GitHub profile."""

    repos_sorted = sorted(
        repos,
        key=lambda repo: repo.get("stargazers_count", 0),
        reverse=True
    )

    languages = calculate_languages(repos)

    stars = total_stars(repos)

    forks = total_forks(repos)

    average = round(
        stars / len(repos),
        2
    ) if repos else 0

    top_repo = (
        repos_sorted[0]
        if repos_sorted
        else {
            "name": "No Repository",
            "stargazers_count": 0
        }
    )

    favorite = favorite_language(languages)

    interest = detect_interest(favorite)

    roadmap = learning_path(interest)

    dev_score = calculate_dev_score(
        user,
        stars,
        forks
    )

    level = get_level(dev_score)

    profile_score = calculate_profile_score(
        user,
        stars,
        forks,
        languages
    )

    grade = get_grade(profile_score)

    strengths, weaknesses = analyze_strengths(
        user,
        stars,
        forks,
        languages
    )

    summary = ai_summary(
        level,
        interest,
        profile_score
    )

    achievements = []

    if stars >= 1000:
        achievements.append("⭐ Open Source Hero")

    if user.get("followers", 0) >= 10000:
        achievements.append("🔥 Community Influencer")

    if user.get("public_repos", 0) >= 50:
        achievements.append("📦 Prolific Developer")

    if favorite == "Python":
        achievements.append("🐍 Python Specialist")

    if favorite == "C":
        achievements.append("⚙️ Systems Programmer")

    if average >= 100:
        achievements.append("🚀 Popular Projects")

    if not achievements:
        achievements.append("🌱 Rising Developer")

    return {

        "repos_sorted": repos_sorted,

        "languages": languages,

        "favorite_language": favorite,

        "interest": interest,

        "learning_path": roadmap,

        "strengths": strengths,

        "weaknesses": weaknesses,

        "summary": summary,

        "profile_score": profile_score,

        "grade": grade,

        "achievements": achievements,

        "total_stars": stars,

        "total_forks": forks,

        "average_stars": average,

        "top_repo": top_repo["name"],

        "top_repo_stars": top_repo["stargazers_count"],

        "dev_score": dev_score,

        "level": level
    }