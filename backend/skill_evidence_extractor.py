import re


# ============================================================
# STEP 10 — PROJECT / SKILL EVIDENCE EXTRACTION
# ============================================================

ROLE_SKILLS = {
    "software_engineer": [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "HTML",
        "CSS",
        "Flask",
        "Django",
        "React",
        "SQL",
        "Git",
        "GitHub",
        "DSA"
    ],

    "ai_ml_engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "Computer Vision",
        "TensorFlow",
        "PyTorch",
        "Scikit-learn",
        "OpenCV",
        "Pandas",
        "NumPy",
        "Flask",
        "Git",
        "GitHub"
    ],

    "data_scientist": [
        "Python",
        "Machine Learning",
        "Statistics",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "Data Analysis",
        "Data Visualization",
        "SQL",
        "NLP"
    ],

    "data_analyst": [
        "Python",
        "SQL",
        "Pandas",
        "NumPy",
        "Data Analysis",
        "Data Visualization",
        "Statistics",
        "Excel"
    ],

    "ui_ux_designer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Figma",
        "UI Design",
        "UX Design"
    ]
}


SKILL_KEYWORDS = {
    "Python": [
        "python", ".py"
    ],

    "Java": [
        "java"
    ],

    "C": [
        " c ", ".c"
    ],

    "C++": [
        "c++", ".cpp"
    ],

    "JavaScript": [
        "javascript", "js", ".js"
    ],

    "HTML": [
        "html", ".html"
    ],

    "CSS": [
        "css", ".css"
    ],

    "Flask": [
        "flask"
    ],

    "Django": [
        "django"
    ],

    "React": [
        "react", "reactjs"
    ],

    "SQL": [
        "sql", "mysql", "postgresql", "sqlite"
    ],

    "Git": [
        "git"
    ],

    "GitHub": [
        "github"
    ],

    "DSA": [
        "data structures",
        "algorithms",
        "dsa"
    ],

    "Machine Learning": [
        "machine learning",
        "machine-learning",
        "ml model",
        "classification",
        "regression",
        "prediction"
    ],

    "Deep Learning": [
        "deep learning",
        "neural network",
        "cnn",
        "rnn",
        "transformer"
    ],

    "NLP": [
        "nlp",
        "natural language processing",
        "text classification",
        "sentiment analysis"
    ],

    "Computer Vision": [
        "computer vision",
        "image processing",
        "object detection",
        "image classification"
    ],

    "TensorFlow": [
        "tensorflow"
    ],

    "PyTorch": [
        "pytorch",
        "torch"
    ],

    "Scikit-learn": [
        "scikit-learn",
        "sklearn"
    ],

    "OpenCV": [
        "opencv",
        "cv2"
    ],

    "Pandas": [
        "pandas"
    ],

    "NumPy": [
        "numpy"
    ],

    "Statistics": [
        "statistics",
        "statistical",
        "probability"
    ],

    "Data Analysis": [
        "data analysis",
        "data analytics",
        "data cleaning"
    ],

    "Data Visualization": [
        "data visualization",
        "visualization",
        "matplotlib",
        "seaborn",
        "plotly"
    ],

    "Figma": [
        "figma"
    ],

    "UI Design": [
        "ui design",
        "user interface"
    ],

    "UX Design": [
        "ux design",
        "user experience"
    ],

    "Excel": [
        "excel",
        "spreadsheet"
    ]
}


def create_search_text(repository_data):
    """
    Combine repository information into searchable text.
    """

    name = repository_data.get("name", "")
    description = repository_data.get("description", "")
    main_language = repository_data.get("main_language", "")
    languages = repository_data.get("languages", [])
    readme = repository_data.get("readme", "")

    text = " ".join([
        str(name),
        str(description),
        str(main_language),
        " ".join(languages),
        str(readme)
    ])

    return text.lower()


def find_skill_evidence(repository_data, target_role):
    """
    Extract skills from one repository based on the selected role.
    """

    if target_role not in ROLE_SKILLS:
        raise ValueError(
            f"Unknown role: {target_role}. "
            f"Available roles: {list(ROLE_SKILLS.keys())}"
        )

    text = create_search_text(repository_data)

    role_skills = ROLE_SKILLS[target_role]

    evidence = []

    for skill in role_skills:

        keywords = SKILL_KEYWORDS.get(skill, [])

        matches = []

        for keyword in keywords:

            # Word-boundary matching for normal words
            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, text):
                matches.append(keyword)

        if matches:

            evidence.append({
                "skill": skill,
                "evidence_count": len(matches),
                "matched_keywords": list(set(matches)),
                "repository": repository_data.get("name"),
                "repository_url": repository_data.get("url")
            })

    return evidence


def calculate_skill_strength(evidence_count):
    """
    Convert evidence count into a simple strength level.
    """

    if evidence_count >= 4:
        return "strong"

    if evidence_count >= 2:
        return "moderate"

    return "basic"


def build_skill_evidence(repository_data, target_role):
    """
    Build final role-aware skill evidence for a repository.
    """

    raw_evidence = find_skill_evidence(
        repository_data,
        target_role
    )

    skills = []

    for item in raw_evidence:

        strength = calculate_skill_strength(
            item["evidence_count"]
        )

        skills.append({
            "skill": item["skill"],
            "strength": strength,
            "evidence_count": item["evidence_count"],
            "matched_keywords": item["matched_keywords"],
            "repository": item["repository"],
            "repository_url": item["repository_url"]
        })

    return {
        "target_role": target_role,
        "repository": repository_data.get("name"),
        "skills": skills
    }
def aggregate_skill_evidence(repository_evidence):
    """
    Combine skill evidence from multiple repositories.
    """

    aggregated = {}

    for repo_result in repository_evidence:

        for skill_data in repo_result.get("skills", []):

            skill = skill_data["skill"]

            if skill not in aggregated:
                aggregated[skill] = {
                    "skill": skill,
                    "repositories": [],
                    "evidence_count": 0
                }

            aggregated[skill]["evidence_count"] += (
                skill_data["evidence_count"]
            )

            if skill_data["repository"] not in aggregated[skill]["repositories"]:
                aggregated[skill]["repositories"].append(
                    skill_data["repository"]
                )

    final_skills = []

    for skill, data in aggregated.items():

        strength = calculate_skill_strength(
            data["evidence_count"]
        )

        final_skills.append({
            "skill": skill,
            "strength": strength,
            "evidence_count": data["evidence_count"],
            "repository_count": len(data["repositories"]),
            "repositories": data["repositories"]
        })

    final_skills.sort(
        key=lambda x: x["evidence_count"],
        reverse=True
    )

    return final_skills

# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":

    import github_client
    from repository_analyzer import build_repository_data

    username = "torvalds"
    target_role = "software_engineer"

    print("\nFetching repositories...")

    repositories = github_client.get_repositories(username)

    all_repository_evidence = []

    for repository in repositories:

        repository_name = repository["name"]

        print(f"\nAnalyzing: {repository_name}")

        languages = github_client.get_repository_languages(
            username,
            repository_name
        )

        readme = github_client.get_repository_readme(
            username,
            repository_name
        )

        repository_data = build_repository_data(
            repository,
            languages,
            readme
        )

        evidence = build_skill_evidence(
            repository_data,
            target_role
        )

        all_repository_evidence.append(evidence)

    aggregated_skills = aggregate_skill_evidence(
        all_repository_evidence
    )

    print("\n===================================")
    print("STEP 10 - AGGREGATED SKILL EVIDENCE")
    print("===================================")

    print("Role:", target_role)

    print("\nSkills:")

    for skill in aggregated_skills:

        print(
            f"- {skill['skill']} "
            f"| Strength: {skill['strength']} "
            f"| Evidence: {skill['evidence_count']} "
            f"| Repositories: {skill['repository_count']}"
        )
