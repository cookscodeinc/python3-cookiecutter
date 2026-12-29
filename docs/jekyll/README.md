# {{ site.title }}

[![License](https://img.shields.io/github/license/{{ site.repository }})](LICENSE.md)

**Author:** {{ site.author }}  
**Version:** {{ site.version }}  

## Overview
{{ site.description }}  

**Utilizes:**  
The **{{ site.title }}** depends on the following repositories for its documentation and sub-features.  

* [cookiecutter-cookiecutter](https://github.com/cookscodeinc/cookiecutter-cookiecutter) is the the parent repository for {{ site.title }}.  Updates from ```cookiecutter_project_upgrader``` are pulled from this repository.
* [Github docs](https://github.com/cookscodeinc/github-docs-cookiecutter) cookiecutter template generation for Github Pages (Jekyll).
* [Sphinx docs](https://github.com/cookscodeinc/sphinx-cookiecutter) cookiecutter template generation for Python Sphinx Documentation.
* [Nutri-Matic](https://github.com/cookscodeinc/nutri-matic) cookiecutter utilities for streamlining development and utilization of Cookiecutter templates.

**Maintains:**  
The **{{ site.title }}** is used to maintain the build and ci/cd structure for the following projects.  

* **[Nutri-Matic](https://github.com/cookscodeinc/nutri-matic)** cookiecutter utilities for streamlining development and utilization of Cookiecutter templates.

***

🛠️ **CI/CD Check List:**

* ![dependency-check](https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/dependency-check.yml/badge.svg)
* ![format-check](https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/format-check.yml/badge.svg)
* ![lint-check](https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/lint-check.yml/badge.svg)
* ![security-audit](https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/security-audit.yml/badge.svg)
* ![spellcheck](https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/spellcheck.yml/badge.svg)
* ![tests](https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/tests.yml/badge.svg)
* ![typecheck](https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/typecheck.yml/badge.svg)

***

**Note:** Unless you are using a newer version of cookiecutter >= 2, ```--no-input``` is necessary for template generation without error.  

## Usage Examples

**Example:** Pull from main branch.  
**Note:** [Nutri-Matic](https://github.com/cookscodeinc/nutri-matic) is needed in active python environment.  

1. Pull Project with cookiecutter command:  

``` shell
$ cookiecutter git@github.com:cookscodeinc/python3-cookiecutter.git \
	--no-input \
	project_name="test-project"  
```

**Example:** Pull from develop branch.  

1. Pull code from development branch while testing updates.  

``` shell
$ cookiecutter git@github.com:cookscodeinc/python3-cookiecutter.git \
	  --checkout develop \
	  --no-input \
	  project_name="test-project"
```
replace ```test-project``` or any of the other variables with real context configuration variables:  

**Note:** replace ```test-project``` or any of the other variables with real context configuration variables.  

***

## 🌱 Getting Started

* [Requirements]({{ site.github_io_url }}/manual/setup-guide/requirements)
* [Installation guide]({{ site.github_io_url }}/manual/introduction/installation-guide)  

### CLA check in generated projects

A project generated with the `CLA` contribution model starts with two checks:

- `.github/workflows/cla.yml` runs CLA Assistant on GitHub.
- `.forgejo/workflows/cla.yml` applies the same rule on a Forgejo server. GitHub ignores it.

The Forgejo check needs a runner with the label `docker` whose image has Python 3, and no settings.
A server's runner can set `COOKSCODEINC_FORGEJO_URL` (the server's address as jobs reach it) and
`COOKSCODEINC_CLA_ACCOUNTS` (its accounts and its own allowlist); the file describes both.

Forgejo runs `.github/workflows` only while a project has no `.forgejo/workflows`. To run the other
generated checks on Forgejo, copy them to `.forgejo/workflows`, all except `cla.yml`: the copy would
replace the Forgejo check, which has the same name. They need a runner with the labels they name
(`ubuntu-latest`, `ubuntu-24.04`); leave out the Pages and release workflows, which only GitHub can run.

Push the first commit to both `main` and `develop`, so that pull requests into either one are checked.
Require `cla / cla (pull_request)` in the branch protection of `main` and `develop`; until then a red or
waiting check does not stop a merge.

To sign: read `cla/v2/agreement.md` and post its signing sentence as a comment on the pull request. Forgejo
does not record that comment by itself: a maintainer checks it, adds the account name to
`cla/v2/signatures.json` on the `cla-signatures` branch and runs this check again. The file has the form
`{"signedContributors": [{"name": "account"}]}`.

Account names on Forgejo and on GitHub are one list. A maintainer whose Forgejo name differs must be covered
before that maintainer's first push: set `COOKSCODEINC_CLA_ACCOUNTS` on the runner (`local` maps a Forgejo
account to the name in the CLA files), or have the name added to `allowlist:` in `.github/workflows/cla.yml`,
which lets the GitHub account of that name through too. That list is read from the branch the pull request goes
into, so a pull request that adds its own author is refused. On a server where anybody can register, a name that
is allowed or has signed can be taken by somebody else.

An author whom Forgejo trusts to run workflows can change the check inside their own pull request: review
`.forgejo/workflows/cla.yml` in every pull request that touches it.

## 📚 Documentation

The {{ site.title }} documentation is available at [docs]({{ site.github_io_url }}).  

## 🤝 Contributing

If you're interested in contributing to the {{ site.title }} project:  
* Start by reading the [contributing guide]({{ site.github_io_url }}/manual/developer-resources/contribute).  
* Learn how to setup your local environment, in our [developer guide]({{ site.github_io_url }}/manual/contribute/developer-guide).  
* Look through our [style guide]({{ site.github_io_url }}/manual/contribute/style-guides/index).  

***

## 🍹 Authors Notes

1. This code currently works with cookiecutter (V2.6) from PyPi's repositories.

## ⚖️ License

{{ site.copyright }}  

This project is licensed under the **{{ site.license }} License**.  
See the [LICENSE]({{ site.repo_blob }}/LICENSE.md) file for the full license text.  

This code is also available under a commercial licence from Cook's Code, Inc.: contact@cookscodeinc.com.  

SPDX-License-Identifier: {{ site.license }}

***

<!--
1. [Organizing cookiecutters in directories](https://cookiecutter.readthedocs.io/en/latest/advanced/directories.html#organizing-cookiecutters-in-directories)  
   * Add freecad paths for freecad projects.  
   * etc.  
2. Create python repository to make it easy to swap nested vars but might eventually use newer version of cookiecutter from pypi.  
3. Update configuration file to include or disclude the Dockerfile (Only needed for a webapp)
4. Create separate repo to utilize cookiecutter 1.7 with custom json config in order to update pyproject.toml variables in 'config' variable.  

-->

## Local development

With Docker and the Compose plugin installed, run from the repository root:

```bash
make -C docs/jekyll run
```

Open [http://localhost:4000/python3-cookiecutter/](http://localhost:4000/python3-cookiecutter/).
The preview uses Ruby 3.3 in a container, mounts the site source read-only,
and reloads the browser when files change. No host Ruby is required.
The container uses your local user and group IDs to read private checkouts
without changing file permissions.
The first image build installs the gems; the pinned remote theme requires
network access. Existing Gemfile.lock dependencies are preserved. For a
new site without a lockfile, gems are resolved inside the image.

Press Ctrl+C to stop the server, or use `make -C docs/jekyll stop` to remove its container
and network. Stop one preview before starting another on the same ports.
For native development with Ruby 3.3, use `make -C docs/jekyll ruby-install` and
`make -C docs/jekyll jekyll-serve`.


## Reviewed release preparation

New Python projects include the shared package verification tools and a
read-only Release Preparation workflow. A production candidate contains
the wheel, source distribution, complete release manifest and SHA-256
checksums; the workflow never publishes to a registry.

From a clean checkout with the development dependencies installed:

```shell
RELEASE_OUTPUT="$(mktemp -d)/candidate" make package-python
```

To propose a version change on a numbered feature branch, provide the
verified published commit and version, then export a patch:

```shell
export RELEASE_BASELINE="<verified published commit>"
export PUBLISHED_VERSION="<verified published version>"
make release-plan
RELEASE_OUTPUT="$(mktemp -d)/prepared" make release-prepare
```

The version selectors cover package metadata and the documentation that
was generated. Direct publication, upload, tagging and version-bump commands
are disabled in generated projects. Publication requires separate
configuration and approval. The current build dependencies are not locked.


## Generator source release preparation

The generator itself has a separate read-only source package workflow.
Use `make release-plan`, `make release-prepare` and `make package-source`
at the generator root. See `docs/release-cycle.md` in the generator
repository for the exact baseline, output directory and checksum checks.
This does not publish packages or modify a generated project's version.
