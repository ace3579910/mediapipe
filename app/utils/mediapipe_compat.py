def require_legacy_solutions(mp):
    if hasattr(mp, "solutions"):
        return mp.solutions

    version = getattr(mp, "__version__", "unknown")
    raise RuntimeError(
        "The installed mediapipe build does not provide the legacy "
        f"`mp.solutions` API required by this project (detected version: {version}). "
        "Use a compatible environment, such as the repo's Docker setup or a Python "
        "3.11 virtual environment with a mediapipe build that includes `solutions`."
    )
