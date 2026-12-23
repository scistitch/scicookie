import nox


@nox.session
def tests(session: nox.Session) -> None:
    """Run unit tests."""
    session.install("pytest")
    session.run("pytest")


@nox.session
def lint(session: nox.Session) -> None:
    """Run linters."""
    session.install("pre-commit")
    session.run("pre-commit", "run", "--all-files")
