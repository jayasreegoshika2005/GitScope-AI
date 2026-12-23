def build_repository_data(repository, languages, readme):

    repository_data = {
        "name": repository["name"],
        "description": repository["description"],
        "main_language": repository["language"],
        "stars": repository["stargazers_count"],
        "forks": repository["forks_count"],
        "url": repository["html_url"],
        "created_at": repository["created_at"],
        "updated_at": repository["updated_at"],
        "languages": list(languages.keys()) if languages else [],
        "readme": readme if readme else ""
    }

    return repository_data


# ----------------------------------
# Test
# ----------------------------------

import github_client


username = "torvalds"
repository_name = "linux"


# Get repository information
repository = github_client.get_repository(
    username,
    repository_name
)


# Get programming languages
languages = github_client.get_repository_languages(
    username,
    repository_name
)


# Get README
readme = github_client.get_repository_readme(
    username,
    repository_name
)


# Build structured repository data
if repository:

    repository_data = build_repository_data(
        repository,
        languages,
        readme
    )

    print("\nStructured Repository Data")
    print("---------------------------")

    print("Name:", repository_data["name"])
    print("Description:", repository_data["description"])
    print("Main Language:", repository_data["main_language"])
    print("Stars:", repository_data["stars"])
    print("Forks:", repository_data["forks"])
    print("URL:", repository_data["url"])

    print("\nLanguages:")
    for language in repository_data["languages"]:
        print("-", language)

    print("\nREADME:")
    print(repository_data["readme"][:1000])

else:

    print("Repository not found")