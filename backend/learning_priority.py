# ============================================================
# STEP 14 — LEARNING PRIORITY ENGINE
# ============================================================

# Importance of skills for each career role
ROLE_SKILL_PRIORITY = {

    "software_engineer": {
        "DSA": 10,
        "Python": 9,
        "C++": 9,
        "Java": 8,
        "SQL": 8,
        "Git": 7,
        "GitHub": 7,
        "JavaScript": 7,
        "React": 7,
        "Flask": 6,
        "Django": 6,
        "HTML": 5,
        "CSS": 5,
        "C": 6
    },

    "ai_ml_engineer": {
        "Python": 10,
        "DSA": 8,
        "Machine Learning": 10,
        "Deep Learning": 9,
        "SQL": 7,
        "NumPy": 8,
        "Pandas": 8,
        "Scikit-learn": 9,
        "TensorFlow": 8,
        "PyTorch": 8,
        "Git": 7,
        "GitHub": 7
    },

    "data_scientist": {
        "Python": 10,
        "SQL": 9,
        "Pandas": 10,
        "NumPy": 9,
        "Machine Learning": 10,
        "Scikit-learn": 9,
        "Statistics": 10,
        "Data Visualization": 8,
        "Git": 6
    },

    "data_analyst": {
        "SQL": 10,
        "Python": 8,
        "Pandas": 9,
        "Excel": 9,
        "Statistics": 9,
        "Data Visualization": 10,
        "Git": 5
    },

    "ui_ux_designer": {
        "HTML": 7,
        "CSS": 8,
        "JavaScript": 6,
        "Figma": 10,
        "UI Design": 10,
        "UX Design": 10,
        "Prototyping": 9
    }
}


# ------------------------------------------------------------
# Calculate priority
# ------------------------------------------------------------

def calculate_priority(skill, skill_status, role_importance):

    """
    Calculate a priority score for a skill.

    Missing skills receive a higher gap score than basic skills.
    Role importance is also considered.
    """

    if skill_status == "missing":
        gap_score = 10

    elif skill_status == "basic":
        gap_score = 7

    elif skill_status == "moderate":
        gap_score = 4

    else:
        gap_score = 1

    priority_score = (
        role_importance * 0.6
        + gap_score * 0.4
    )

    return round(priority_score, 2)


# ------------------------------------------------------------
# Determine skill status
# ------------------------------------------------------------

def get_skill_status(skill, gap_report):

    if skill in gap_report["missing_skills"]:
        return "missing"

    if skill in gap_report["basic_skills"]:
        return "basic"

    if skill in gap_report["moderate_skills"]:
        return "moderate"

    if skill in gap_report["strong_skills"]:
        return "strong"

    return "unknown"


# ------------------------------------------------------------
# Build priority report
# ------------------------------------------------------------

def build_priority_report(gap_report):

    target_role = gap_report["target_role"]

    if target_role not in ROLE_SKILL_PRIORITY:

        raise ValueError(
            f"No priority data available for role: {target_role}"
        )

    role_priorities = ROLE_SKILL_PRIORITY[target_role]

    priority_list = []

    for skill, importance in role_priorities.items():

        status = get_skill_status(
            skill,
            gap_report
        )

        # Only recommend skills that need improvement
        if status in ["missing", "basic", "moderate"]:

            priority_score = calculate_priority(
                skill,
                status,
                importance
            )

            priority_list.append({
                "skill": skill,
                "status": status,
                "role_importance": importance,
                "priority_score": priority_score
            })

    # Highest priority first
    priority_list.sort(
        key=lambda x: x["priority_score"],
        reverse=True
    )

    # Assign priority levels
    for item in priority_list:

        score = item["priority_score"]

        if score >= 8:
            item["priority"] = "HIGH"

        elif score >= 6:
            item["priority"] = "MEDIUM"

        else:
            item["priority"] = "LOW"

    return {
        "target_role": target_role,
        "priority_list": priority_list
    }


# ============================================================
# STEP 14 — TEST
# ============================================================

if __name__ == "__main__":

    import github_client

    from repository_analyzer import build_repository_data

    from skill_evidence_extractor import (
        build_skill_evidence,
        aggregate_skill_evidence
    )

    from skill_score import build_skill_score_report

    from skill_gap_analyzer import build_skill_gap_report


    # --------------------------------------------------------
    # Test user
    # --------------------------------------------------------

    username = "torvalds"

    target_role = "software_engineer"


    print("\nFetching repositories...")

    repositories = github_client.get_repositories(
        username
    )


    if repositories is None:

        print(
            "\nERROR: Could not fetch repositories."
        )

        print(
            "Check your GitHub API token."
        )

        exit()


    all_repository_evidence = []


    # --------------------------------------------------------
    # Analyze repositories
    # --------------------------------------------------------

    for repository in repositories:

        repository_name = repository["name"]

        print(
            f"\nAnalyzing: {repository_name}"
        )


        languages = (
            github_client.get_repository_languages(
                username,
                repository_name
            )
        )


        readme = (
            github_client.get_repository_readme(
                username,
                repository_name
            )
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


        all_repository_evidence.append(
            evidence
        )


    # --------------------------------------------------------
    # STEP 10
    # --------------------------------------------------------

    aggregated_skills = aggregate_skill_evidence(
        all_repository_evidence
    )


    # --------------------------------------------------------
    # STEP 11
    # --------------------------------------------------------

    score_report = build_skill_score_report(
        aggregated_skills,
        target_role
    )


    scored_skills = score_report["skills"]


    # --------------------------------------------------------
    # STEP 12
    # --------------------------------------------------------

    gap_report = build_skill_gap_report(
        scored_skills,
        target_role
    )


    # --------------------------------------------------------
    # STEP 14
    # --------------------------------------------------------

    priority_report = build_priority_report(
        gap_report
    )


    # ========================================================
    # PRINT RESULTS
    # ========================================================

    print("\n===================================")
    print("STEP 14 - LEARNING PRIORITY")
    print("===================================")

    print(
        "\nRole:",
        priority_report["target_role"]
    )


    print(
        "\nSkill Coverage:",
        gap_report["skill_coverage"],
        "%"
    )


    print("\nLearning Priorities:")


    if not priority_report["priority_list"]:

        print(
            "\nNo skill improvements required."
        )


    else:

        for index, item in enumerate(
            priority_report["priority_list"],
            start=1
        ):

            print("\n-----------------------------------")

            print(
                f"{index}. {item['skill']}"
            )

            print(
                "Status:",
                item["status"]
            )

            print(
                "Role Importance:",
                item["role_importance"],
                "/ 10"
            )

            print(
                "Priority Score:",
                item["priority_score"]
            )

            print(
                "Priority:",
                item["priority"]
            )


    # --------------------------------------------------------
    # Recommended starting skill
    # --------------------------------------------------------

    if priority_report["priority_list"]:

        top_skill = priority_report[
            "priority_list"
        ][0]

        print("\n===================================")
        print("RECOMMENDED STARTING SKILL")
        print("===================================")

        print(
            "\nStart with:",
            top_skill["skill"]
        )

        print(
            "Priority:",
            top_skill["priority"]
        )

        print(
            "Reason:",
            f"{top_skill['skill']} has a "
            f"{top_skill['status']} skill level and "
            f"is important for the "
            f"{target_role.replace('_', ' ')} role."
        )


    print("\n===================================")
    print("STEP 14 COMPLETE")
    print("===================================")