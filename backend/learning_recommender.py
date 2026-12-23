# ============================================================
# STEP 13 — LEARNING RECOMMENDATION ENGINE
# ============================================================

from skill_evidence_extractor import ROLE_SKILLS


# ------------------------------------------------------------
# Learning recommendations for each skill
# ------------------------------------------------------------

LEARNING_RECOMMENDATIONS = {

    "Python": {
        "topics": [
            "Python fundamentals",
            "Functions and modules",
            "Object-oriented programming",
            "File handling",
            "Exception handling"
        ],
        "project": "Build a Python-based Expense Tracker"
    },

    "Java": {
        "topics": [
            "Java fundamentals",
            "Object-oriented programming",
            "Collections Framework",
            "Exception handling",
            "Multithreading"
        ],
        "project": "Build a Java-based Student Management System"
    },

    "C": {
        "topics": [
            "C fundamentals",
            "Pointers",
            "Structures",
            "Memory management",
            "File handling"
        ],
        "project": "Build a C-based Library Management System"
    },

    "C++": {
        "topics": [
            "C++ fundamentals",
            "STL",
            "Object-oriented programming",
            "Pointers and references",
            "Templates"
        ],
        "project": "Build a C++ Banking Management System"
    },

    "JavaScript": {
        "topics": [
            "JavaScript fundamentals",
            "DOM manipulation",
            "ES6 features",
            "Asynchronous JavaScript",
            "Promises and async/await"
        ],
        "project": "Build an Interactive To-Do Application"
    },

    "HTML": {
        "topics": [
            "HTML fundamentals",
            "Semantic HTML",
            "Forms",
            "Tables",
            "Accessibility"
        ],
        "project": "Build a Personal Portfolio Website"
    },

    "CSS": {
        "topics": [
            "CSS fundamentals",
            "Flexbox",
            "CSS Grid",
            "Responsive design",
            "Animations"
        ],
        "project": "Build a Responsive Portfolio Website"
    },

    "Flask": {
        "topics": [
            "Flask fundamentals",
            "Routing",
            "Templates",
            "REST APIs",
            "Database integration"
        ],
        "project": "Build a Flask REST API"
    },

    "Django": {
        "topics": [
            "Django fundamentals",
            "Models",
            "Views",
            "Templates",
            "Django REST Framework"
        ],
        "project": "Build a Django Blog Application"
    },

    "React": {
        "topics": [
            "React fundamentals",
            "Components",
            "Props",
            "State",
            "Hooks"
        ],
        "project": "Build a React Task Management Application"
    },

    "SQL": {
        "topics": [
            "SQL fundamentals",
            "SELECT queries",
            "JOIN operations",
            "GROUP BY and aggregate functions",
            "Subqueries"
        ],
        "project": "Build a Student Database Management System"
    },

    "Git": {
        "topics": [
            "Git fundamentals",
            "Branches",
            "Merging",
            "Rebasing",
            "Conflict resolution"
        ],
        "project": "Create and manage a collaborative Git project"
    },

    "GitHub": {
        "topics": [
            "GitHub repositories",
            "Pull requests",
            "Issues",
            "GitHub Actions",
            "Open-source contribution"
        ],
        "project": "Contribute to an open-source GitHub project"
    },

    "DSA": {
        "topics": [
            "Arrays and Strings",
            "Linked Lists",
            "Stacks and Queues",
            "Trees and Graphs",
            "Sorting and Searching",
            "Dynamic Programming"
        ],
        "project": "Build an Algorithm Visualizer"
    },

    "Machine Learning": {
        "topics": [
            "Supervised Learning",
            "Unsupervised Learning",
            "Regression",
            "Classification",
            "Model Evaluation"
        ],
        "project": "Build a Machine Learning Prediction System"
    },

    "Deep Learning": {
        "topics": [
            "Neural Networks",
            "Backpropagation",
            "CNNs",
            "RNNs",
            "Transfer Learning"
        ],
        "project": "Build an Image Classification System"
    },

    "NLP": {
        "topics": [
            "Text preprocessing",
            "Tokenization",
            "TF-IDF",
            "Word embeddings",
            "Text classification"
        ],
        "project": "Build a News Classification System"
    },

    "Computer Vision": {
        "topics": [
            "Image processing",
            "Image classification",
            "Object detection",
            "Image segmentation",
            "OpenCV"
        ],
        "project": "Build an Object Detection Application"
    },

    "TensorFlow": {
        "topics": [
            "TensorFlow fundamentals",
            "Keras",
            "Neural network construction",
            "Model training",
            "Model deployment"
        ],
        "project": "Build a TensorFlow Image Classifier"
    },

    "PyTorch": {
        "topics": [
            "PyTorch tensors",
            "Neural networks",
            "Datasets and DataLoaders",
            "Model training",
            "Model evaluation"
        ],
        "project": "Build an Image Classification Model"
    },

    "Scikit-learn": {
        "topics": [
            "Data preprocessing",
            "Classification",
            "Regression",
            "Clustering",
            "Model evaluation"
        ],
        "project": "Build an End-to-End ML Pipeline"
    },

    "OpenCV": {
        "topics": [
            "Image processing",
            "Video processing",
            "Feature detection",
            "Object detection",
            "Camera applications"
        ],
        "project": "Build a Real-Time Computer Vision Application"
    },

    "Pandas": {
        "topics": [
            "DataFrames",
            "Data cleaning",
            "Data filtering",
            "Data aggregation",
            "Data analysis"
        ],
        "project": "Build a Data Analysis Dashboard"
    },

    "NumPy": {
        "topics": [
            "Arrays",
            "Array operations",
            "Broadcasting",
            "Linear algebra",
            "Numerical computation"
        ],
        "project": "Build a Numerical Data Analysis Project"
    }
}


# ------------------------------------------------------------
# Generate recommendations
# ------------------------------------------------------------

def generate_recommendations(gap_report):

    recommendations = []

    skills_to_learn = (
        gap_report["missing_skills"]
        + gap_report["basic_skills"]
    )

    for skill in skills_to_learn:

        if skill in LEARNING_RECOMMENDATIONS:

            recommendation = LEARNING_RECOMMENDATIONS[skill]

            recommendations.append({
                "skill": skill,
                "topics": recommendation["topics"],
                "project": recommendation["project"]
            })

    return recommendations


# ------------------------------------------------------------
# Build final recommendation report
# ------------------------------------------------------------

def build_learning_report(gap_report):

    recommendations = generate_recommendations(
        gap_report
    )

    return {
        "target_role": gap_report["target_role"],
        "skill_coverage": gap_report["skill_coverage"],
        "recommendations": recommendations
    }


# ============================================================
# STEP 13 — TEST
# ============================================================
def analyze_github(username, target_role):

    import github_client

    from repository_analyzer import build_repository_data

    from skill_evidence_extractor import (
        build_skill_evidence,
        aggregate_skill_evidence
    )

    from skill_score import build_skill_score_report

    from skill_gap_analyzer import build_skill_gap_report

    print("\nFetching repositories...")

    repositories = github_client.get_repositories(username)

    # Handle GitHub API failure
    if repositories is None:
        return {
            "success": False,
            "error": "Could not fetch repositories"
        }

    all_repository_evidence = []

    # -----------------------------------------
    # Analyze repositories
    # -----------------------------------------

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

    # -----------------------------------------
    # STEP 10 — Skill Evidence
    # -----------------------------------------

    aggregated_skills = aggregate_skill_evidence(
        all_repository_evidence
    )

    # -----------------------------------------
    # STEP 11 — Skill Scoring
    # -----------------------------------------

    score_report = build_skill_score_report(
        aggregated_skills,
        target_role
    )

    scored_skills = score_report["skills"]

    # -----------------------------------------
    # STEP 12 — Skill Gap Analysis
    # -----------------------------------------

    gap_report = build_skill_gap_report(
        scored_skills,
        target_role
    )

    # -----------------------------------------
    # STEP 13 — Learning Recommendations
    # -----------------------------------------

    learning_report = build_learning_report(
        gap_report
    )

    # -----------------------------------------
    # Return complete result to Flask
    # -----------------------------------------

    return {
        "success": True,
        "username": username,
        "target_role": target_role,
        "score_report": score_report,
        "gap_report": gap_report,
        "learning_report": learning_report
    }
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
    # User information
    # --------------------------------------------------------

    username = "torvalds"

    target_role = "software_engineer"


    print("\nFetching repositories...")

    repositories = github_client.get_repositories(
        username
    )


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
    # STEP 10 — Skill Evidence
    # --------------------------------------------------------

    aggregated_skills = aggregate_skill_evidence(
        all_repository_evidence
    )


    # --------------------------------------------------------
    # STEP 11 — Skill Scoring
    # --------------------------------------------------------

    score_report = build_skill_score_report(
        aggregated_skills,
        target_role
    )


    scored_skills = score_report["skills"]


    # --------------------------------------------------------
    # STEP 12 — Skill Gap Analysis
    # --------------------------------------------------------

    gap_report = build_skill_gap_report(
        scored_skills,
        target_role
    )


    # --------------------------------------------------------
    # STEP 13 — Learning Recommendations
    # --------------------------------------------------------

    learning_report = build_learning_report(
        gap_report
    )


    # ========================================================
    # PRINT RESULTS
    # ========================================================

    print("\n===================================")
    print("STEP 13 - LEARNING RECOMMENDATIONS")
    print("===================================")

    print(
        "\nRole:",
        learning_report["target_role"]
    )

    print(
        "Skill Coverage:",
        learning_report["skill_coverage"],
        "%"
    )


    print("\nRecommended Learning:")


    if not learning_report["recommendations"]:

        print("No recommendations available.")


    else:

        for index, recommendation in enumerate(
            learning_report["recommendations"],
            start=1
        ):

            print("\n-----------------------------------")

            print(
                f"{index}. Skill: "
                f"{recommendation['skill']}"
            )

            print("\nTopics to Learn:")

            for topic in recommendation["topics"]:

                print("  →", topic)


            print(
                "\nRecommended Project:"
            )

            print(
                "  →",
                recommendation["project"]
            )

    print("\n===================================")
    print("STEP 13 COMPLETE")
    print("===================================")