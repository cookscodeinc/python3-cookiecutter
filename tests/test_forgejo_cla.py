# test_forgejo_cla.py for python3-cookiecutter
#
# SPDX-FileCopyrightText: Copyright (c) 2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Run the generated Forgejo CLA check against a stand-in for Forgejo's API."""

import base64
import json
import os
import subprocess
import sys
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qsl

import pytest
import yaml
from cookiecutter.main import cookiecutter

ROOT = Path(__file__).resolve().parents[1]
CHECK = ".forgejo/workflows/cla.yml"
ALLOWLIST = ".github/workflows/cla.yml"
PAGE_MAXIMUM = 50
SITE = json.dumps(
    {
        "local": {"local-agent": "site-bot"},
        "email": {"Agent@example.invalid": "site-bot"},
        "allowlist": ["site-bot"],
    }
)


def bake(output: Path, **overrides: str) -> Path:
    """Generate a project for a personal account, without external setup."""
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("CI", "true")
        return Path(
            cookiecutter(
                str(ROOT),
                no_input=True,
                output_dir=str(output),
                extra_context={"github_username": "example-owner", **overrides},
            )
        )


@pytest.fixture(scope="module")
def baked(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """One generated project for all checks."""
    return bake(tmp_path_factory.mktemp("project"))


@pytest.fixture
def forgejo(baked: Path) -> Iterator[ThreadingHTTPServer]:
    """Answer the check's API calls with the generated files and the test's commits."""

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_: object) -> None:
            """Keep the test output quiet."""

        def do_GET(self) -> None:
            """Serve pull request commits and file contents; anything else is missing."""
            path, _, query = self.path.partition("?")
            body: object = None
            if self.headers["Authorization"] != "token job-token":
                pass  # Like Forgejo: a private repository is missing without the token.
            elif path == "/api/v1/repos/example/project/pulls/7/commits":
                # Like Forgejo: a page holds at most the server's own maximum.
                asked = {key: int(value) for key, value in parse_qsl(query)}
                size = min(asked.get("limit", 30), PAGE_MAXIMUM)
                first = (asked.get("page", 1) - 1) * size
                body = server.commits[first : first + size]  # type: ignore[attr-defined]
            elif path.endswith(f"/contents/{ALLOWLIST}") and query == "ref=main":
                body = (baked / ALLOWLIST).read_text()
            elif path.endswith("/contents/cla/v2/signatures.json"):
                assert query == "ref=cla-signatures"
                body = server.signatures  # type: ignore[attr-defined]
            broken = server.broken and server.broken in query  # type: ignore[attr-defined]
            self.send_response(500 if broken else 404 if body is None else 200)
            self.end_headers()
            if isinstance(body, str):
                body = {"content": base64.b64encode(body.encode()).decode()}
            self.wfile.write(json.dumps(body).encode())

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.commits = []  # type: ignore[attr-defined]
    server.signatures = None  # type: ignore[attr-defined]
    server.broken = None  # type: ignore[attr-defined]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield server
    server.shutdown()
    server.server_close()


def commit(
    login: str | None, email: str = "someone@example.invalid"
) -> dict[str, object]:
    """One pull request commit as Forgejo's API lists it."""
    return {
        "sha": "0123456789abcdef",
        "author": {"login": login} if login else None,
        "commit": {"author": {"email": email}},
    }


def run_check(
    baked: Path, forgejo: ThreadingHTTPServer, **settings: str
) -> subprocess.CompletedProcess[str]:
    """Run the generated workflow's own script, as a runner would."""
    (step,) = yaml.safe_load((baked / CHECK).read_text())["jobs"]["cla"]["steps"]
    address = f"http://127.0.0.1:{forgejo.server_port}"
    values = {
        "${{ secrets.GITHUB_TOKEN }}": "job-token",
        "${{ github.server_url }}": address,
        "${{ github.repository }}": "example/project",
        "${{ github.event.pull_request.number }}": "7",
        "${{ github.event.pull_request.base.ref }}": "main",
    }
    return subprocess.run(
        ["bash", "-euo", "pipefail", "-c", step["run"]],
        env={
            "PATH": os.environ["PATH"],
            **{name: values[value] for name, value in step["env"].items()},
            **settings,
        },
        capture_output=True,
        text=True,
        check=False,
    )


def owner(baked: Path) -> str:
    """The account the generated allowlist names first."""
    steps = yaml.safe_load((baked / ALLOWLIST).read_text())["jobs"]["CLAAssistant"][
        "steps"
    ]
    return str(steps[-1]["with"]["allowlist"].split(",")[0])


def test_covered_and_uncovered_authors(
    baked: Path, forgejo: ThreadingHTTPServer
) -> None:
    """With no site settings the generated allowlist decides, and an unknown author fails."""
    forgejo.commits = [commit(owner(baked))]  # type: ignore[attr-defined]
    result = run_check(baked, forgejo)
    assert result.returncode == 0, result.stderr
    assert "every commit author is covered" in result.stdout
    forgejo.commits += [commit("stranger"), commit(None)]  # type: ignore[attr-defined]
    result = run_check(baked, forgejo)
    assert result.returncode == 1
    assert "-> stranger" in result.stdout
    assert "-> no account" in result.stdout
    assert "Forgejo records no signature from a comment" in result.stdout


def test_github_noreply_addresses(baked: Path, forgejo: ThreadingHTTPServer) -> None:
    """A GitHub noreply address counts as the account in it, and no more than that."""
    address = "1+{}@users.noreply.github.com"
    forgejo.commits = [commit(None, address.format(owner(baked)))]  # type: ignore[attr-defined]
    result = run_check(baked, forgejo)
    assert result.returncode == 0, result.stdout
    forgejo.commits = [commit(None, address.format("stranger"))]  # type: ignore[attr-defined]
    result = run_check(baked, forgejo)
    assert result.returncode == 1
    assert "-> stranger" in result.stdout


def test_signed_author(baked: Path, forgejo: ThreadingHTTPServer) -> None:
    """A recorded signature covers an author who is not on the allowlist."""
    forgejo.commits = [commit("contributor")]  # type: ignore[attr-defined]
    assert run_check(baked, forgejo).returncode == 1
    forgejo.signatures = json.dumps(  # type: ignore[attr-defined]
        {"signedContributors": [{"name": "contributor"}]}
    )
    assert run_check(baked, forgejo).returncode == 0


def test_every_page_of_commits_is_checked(
    baked: Path, forgejo: ThreadingHTTPServer, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An uncovered author is found on any page, and a pull request needs a commit."""
    for size in (50, 20):
        monkeypatch.setattr(sys.modules[__name__], "PAGE_MAXIMUM", size)
        forgejo.commits = [commit(owner(baked))] * 130  # type: ignore[attr-defined]
        result = run_check(baked, forgejo)
        assert result.returncode == 0, result.stdout
        assert "130 commit(s)" in result.stdout
        forgejo.commits.append(commit("stranger"))  # type: ignore[attr-defined]
        result = run_check(baked, forgejo)
        assert result.returncode == 1
        assert "-> stranger" in result.stdout
    forgejo.commits = []  # type: ignore[attr-defined]
    result = run_check(baked, forgejo)
    assert result.returncode == 1
    assert "found no commits" in result.stderr


def test_server_error_is_not_the_last_page(
    baked: Path, forgejo: ThreadingHTTPServer
) -> None:
    """A page that Forgejo cannot serve fails the check instead of ending the list."""
    forgejo.commits = [commit(owner(baked))] * 60  # type: ignore[attr-defined]
    assert run_check(baked, forgejo).returncode == 0
    forgejo.broken = "page=2"  # type: ignore[attr-defined]
    result = run_check(baked, forgejo)
    assert result.returncode != 0
    assert "HTTP Error 500" in result.stderr


def test_site_settings_add_to_the_repository_allowlist(
    baked: Path, forgejo: ThreadingHTTPServer
) -> None:
    """The site's accounts pass in a new personal repository, beside its own allowlist."""
    forgejo.commits = [  # type: ignore[attr-defined]
        commit("local-agent"),
        commit(None, "agent@example.invalid"),
        commit(owner(baked)),
    ]
    assert run_check(baked, forgejo).returncode == 1
    result = run_check(baked, forgejo, COOKSCODEINC_CLA_ACCOUNTS=SITE)
    assert result.returncode == 0, result.stdout
    forgejo.commits.append(commit("stranger"))  # type: ignore[attr-defined]
    assert run_check(baked, forgejo, COOKSCODEINC_CLA_ACCOUNTS=SITE).returncode == 1


def test_site_address_replaces_the_public_one(
    baked: Path, forgejo: ThreadingHTTPServer
) -> None:
    """Jobs that reach Forgejo at another address use the site's setting."""
    forgejo.commits = [commit(owner(baked))]  # type: ignore[attr-defined]
    address = f"http://127.0.0.1:{forgejo.server_port}/"
    env = {"SERVER_URL": "http://forgejo.example.invalid"}
    assert run_check(baked, forgejo, **env).returncode != 0
    assert (
        run_check(baked, forgejo, **env, COOKSCODEINC_FORGEJO_URL=address).returncode
        == 0
    )


def test_workflow_carries_no_site_values(baked: Path) -> None:
    """Any Forgejo can run the file: common label, no image, required check name unchanged."""
    text = (baked / CHECK).read_text()
    workflow = yaml.safe_load(text)
    assert workflow["name"] == "cla"
    assert workflow[True] == {"pull_request": {"branches": ["develop", "main"]}}
    assert workflow["permissions"] == {"contents": "read", "pull-requests": "read"}
    (job,) = workflow["jobs"].values()
    assert list(workflow["jobs"]) == ["cla"]
    assert job["runs-on"] == "docker"
    assert "container" not in job
    assert "cookiecutter." not in text


def test_dco_and_default_branch(tmp_path: Path) -> None:
    """The DCO model gets no CLA check; another default branch is checked like main."""
    project = bake(tmp_path / "dco", contribution_model="DCO")
    other = bake(tmp_path / "other", _default_branch="trunk")
    assert not (project / ".forgejo").exists()
    workflow = yaml.safe_load((other / CHECK).read_text())
    assert workflow[True]["pull_request"]["branches"] == ["develop", "trunk"]
