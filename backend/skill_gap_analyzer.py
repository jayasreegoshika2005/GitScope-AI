# ============================================================
# STEP 12 — SKILL GAP ANALYSIS
# ============================================================

from skill_evidence_extractor import ROLE_SKILLS


def analyze_skill_gaps(scored_skills, target_role):
    """
    Compare detected GitHub skills with the skills required
    for the selected career role.
    """

    if target_role not in ROLE_SKILLS:
        raise ValueError(
            f"Unknown role: {target_role}. "
            f"Available roles: {list(ROLE_SKILLS.keys())}"
        )

    required_skills = ROLE_SKILLS[target_role]

    # Create a quick lookup of detected skills
    detected_skills = {}

    for skill in scored_skills:
        detected_skills[skill["skill"]] = skill

    strong_skills = []
    moderate_skills = []
    basic_skills = []
    missing_skills = []

    for required_skill in required_skills:

        if required_skill not in detected_skills:

            missing_skills.append(required_skill)

        else:

            skill_data = detected_skills[required_skill]

            strength = skill_data["strength"]

            if strength == "strong":
                strong_skills.append(required_skill)

            elif strength == "moderate":
                moderate_skills.append(required_skill)

            else:
                basic_skills.append(required_skill)

    return {
        "target_role": target_role,
        "strong_skills": strong_skills,
        "moderate_skills": moderate_skills,
        "basic_skills": basic_skills,
        "missing_skills": missing_skills
    }


def build_skill_gap_report(scored_skills, target_role):
    """
    Build the final Step 12 report.
    """

    gap_analysis = analyze_skill_gaps(
        scored_skills,
        target_role
    )

    total_required = len(ROLE_SKILLS[target_role])

    detected_count = (
        len(gap_analysis["strong_skills"])
        + len(gap_analysis["moderate_skills"])
        + len(gap_analysis["basic_skills"])
    )

    missing_count = len(gap_analysis["missing_skills"])

    if total_required > 0:
        skill_coverage = round(
            (detected_count / total_required) * 100
        )
    else:
        skill_coverage = 0

    return {
        "target_role": target_role,
        "total_required_skills": total_required,
        "detected_skills": detected_count,
        "missing_skills_count": missing_count,
        "skill_coverage": skill_coverage,
        "strong_skills": gap_analysis["strong_skills"],
        "moderate_skills": gap_analysis["moderate_skills"],
        "basic_skills": gap_analysis["basic_skills"],
        "missing_skills": gap_analysis["missing_skills"]
    }


# ============================================================
# STEP 12 — TEST
# ============================================================

if __name__ == "__main__":

    import github_client

    from repository_analyzer import build_repository_data

    from skill_evidence_extractor import (
        build_skill_evidence,
        aggregate_skill_evidence
    )

    from skill_score import build_skill_score_report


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


    # --------------------------------------------------------
    # STEP 10 — Aggregate Skills
    # --------------------------------------------------------

    aggregated_skills = aggregate_skill_evidence(
        all_repository_evidence
    )


    # --------------------------------------------------------
    # STEP 11 — Calculate Skill Scores
    # --------------------------------------------------------

    score_report = build_skill_score_report(
        aggregated_skills,
        target_role
    )


    scored_skills = score_report["skills"]


    # --------------------------------------------------------
    # STEP 12 — Analyze Skill Gaps
    # --------------------------------------------------------

    gap_report = build_skill_gap_report(
        scored_skills,
        target_role
    )


    # ========================================================
    # PRINT RESULTS
    # ========================================================

    print("\n===================================")
    print("STEP 12 - SKILL GAP ANALYSIS")
    print("===================================")

    print("\nRole:", gap_report["target_role"])

    print(
        "\nSkill Coverage:",
        gap_report["skill_coverage"],
        "%"
    )

    print(
        "Required Skills:",
        gap_report["total_required_skills"]
    )

    print(
        "Detected Skills:",
        gap_report["detected_skills"]
    )

    print(
        "Missing Skills:",
        gap_report["missing_skills_count"]
    )


    print("\nStrong Skills:")

    if gap_report["strong_skills"]:

        for skill in gap_report["strong_skills"]:
            print("✓", skill)

    else:
        print("None")


    print("\nModerate Skills:")

    if gap_report["moderate_skills"]:

        for skill in gap_report["moderate_skills"]:
            print("•", skill)

    else:
        print("None")


    print("\nBasic Skills:")

    if gap_report["basic_skills"]:

        for skill in gap_report["basic_skills"]:
            print("⚠", skill)

    else:
        print("None")


    print("\nMissing Skills:")

    if gap_report["missing_skills"]:

        for skill in gap_report["missing_skills"]:
            print("❌", skill)

    else:
        print("None")