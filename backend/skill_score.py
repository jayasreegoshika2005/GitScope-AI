# ============================================================
# STEP 11 — ROLE-BASED SKILL SCORING
# ============================================================

from skill_evidence_extractor import ROLE_SKILLS


def calculate_skill_score(evidence_count, repository_count):
    """
    Calculate a skill score from 0–100.

    Evidence count shows how strongly the skill appears.
    Repository count shows how consistently the skill appears
    across projects.
    """

    # Evidence contribution
    evidence_score = min(evidence_count * 15, 60)

    # Repository contribution
    repository_score = min(repository_count * 10, 40)

    # Final score
    score = evidence_score + repository_score

    # Maximum score = 100
    return min(score, 100)


def score_skills(aggregated_skills):
    """
    Calculate scores for all detected skills.
    """

    scored_skills = []

    for skill_data in aggregated_skills:

        score = calculate_skill_score(
            skill_data["evidence_count"],
            skill_data["repository_count"]
        )

        scored_skills.append({
            "skill": skill_data["skill"],
            "score": score,
            "strength": skill_data["strength"],
            "evidence_count": skill_data["evidence_count"],
            "repository_count": skill_data["repository_count"],
            "repositories": skill_data["repositories"]
        })

    # Highest scoring skills first
    scored_skills.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored_skills


def calculate_overall_score(scored_skills, target_role):
    """
    Calculate the overall GitHub score for the selected role.
    """

    required_skills = ROLE_SKILLS[target_role]

    total_score = 0
    detected_count = 0

    for skill in required_skills:

        for detected_skill in scored_skills:

            if detected_skill["skill"] == skill:

                total_score += detected_skill["score"]
                detected_count += 1

                break

    if detected_count == 0:
        return 0

    overall_score = total_score / len(required_skills)

    return round(overall_score)


def build_skill_score_report(aggregated_skills, target_role):
    """
    Build the final Step 11 skill scoring report.
    """

    scored_skills = score_skills(aggregated_skills)

    overall_score = calculate_overall_score(
        scored_skills,
        target_role
    )

    return {
        "target_role": target_role,
        "overall_score": overall_score,
        "skills": scored_skills
    }


# ============================================================
# STEP 11 — TEST
# ============================================================

if __name__ == "__main__":

    import github_client
    from repository_analyzer import build_repository_data
    from skill_evidence_extractor import (
        build_skill_evidence,
        aggregate_skill_evidence
    )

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

    # Aggregate Step 10 results
    aggregated_skills = aggregate_skill_evidence(
        all_repository_evidence
    )

    # Calculate Step 11 scores
    report = build_skill_score_report(
        aggregated_skills,
        target_role
    )

    # ========================================================
    # PRINT RESULTS
    # ========================================================

    print("\n===================================")
    print("STEP 11 - ROLE-BASED SKILL SCORING")
    print("===================================")

    print("\nRole:", report["target_role"])

    print("\nOverall GitHub Role Score:",
          report["overall_score"], "/ 100")

    print("\nSkill Scores:")

    for skill in report["skills"]:

        print(
            f"- {skill['skill']} "
            f"| Score: {skill['score']}/100 "
            f"| Strength: {skill['strength']} "
            f"| Evidence: {skill['evidence_count']} "
            f"| Repositories: {skill['repository_count']}"
        )