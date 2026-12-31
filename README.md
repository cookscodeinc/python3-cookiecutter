<!--
  Auto-generated file. Do not edit directly.
  Edit docs/jekyll/README.md instead.
  Run ```make readme``` to regenerate this file
-->
<h1 id="python3-cookiecutter">python3-cookiecutter</h1>

<p><a href="LICENSE.md"><img src="https://img.shields.io/github/license/cookscodeinc/python3-cookiecutter" alt="License" /></a></p>

<p><strong>Author:</strong> Jared W. Cook<br />
<strong>Version:</strong> 0.1.0</p>

<h2 id="overview">Overview</h2>
<p><strong>Python3 cookiecutter</strong> template project + <strong>Github docs</strong> template generation + <strong>Sphinx docs</strong> template generation.</p>

<p><strong>Utilizes:</strong><br />
The <strong>python3-cookiecutter</strong> depends on the following repositories for its documentation and sub-features.</p>

<ul>
  <li><a href="https://github.com/cookscodeinc/cookiecutter-cookiecutter">cookiecutter-cookiecutter</a> is the the parent repository for python3-cookiecutter.  Updates from <code class="language-plaintext highlighter-rouge">cookiecutter_project_upgrader</code> are pulled from this repository.</li>
  <li><a href="https://github.com/cookscodeinc/github-docs-cookiecutter">Github docs</a> cookiecutter template generation for Github Pages (Jekyll).</li>
  <li><a href="https://github.com/cookscodeinc/sphinx-cookiecutter">Sphinx docs</a> cookiecutter template generation for Python Sphinx Documentation.</li>
  <li><a href="https://github.com/cookscodeinc/nutri-matic">Nutri-Matic</a> cookiecutter utilities for streamlining development and utilization of Cookiecutter templates.</li>
</ul>

<p><strong>Maintains:</strong><br />
The <strong>python3-cookiecutter</strong> is used to maintain the build and ci/cd structure for the following projects.</p>

<ul>
  <li><strong><a href="https://github.com/cookscodeinc/nutri-matic">Nutri-Matic</a></strong> cookiecutter utilities for streamlining development and utilization of Cookiecutter templates.</li>
</ul>

<hr />

<p>🛠️ <strong>CI/CD Check List:</strong></p>

<ul>
  <li><img src="https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/dependency-check.yml/badge.svg" alt="dependency-check" /></li>
  <li><img src="https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/format-check.yml/badge.svg" alt="format-check" /></li>
  <li><img src="https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/lint-check.yml/badge.svg" alt="lint-check" /></li>
  <li><img src="https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/security-audit.yml/badge.svg" alt="security-audit" /></li>
  <li><img src="https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/spellcheck.yml/badge.svg" alt="spellcheck" /></li>
  <li><img src="https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/tests.yml/badge.svg" alt="tests" /></li>
  <li><img src="https://github.com/cookscodeinc/python3-cookiecutter/actions/workflows/typecheck.yml/badge.svg" alt="typecheck" /></li>
</ul>

<hr />

<p><strong>Note:</strong> Unless you are using a newer version of cookiecutter &gt;= 2, <code class="language-plaintext highlighter-rouge">--no-input</code> is necessary for template generation without error.</p>

<h2 id="usage-examples">Usage Examples</h2>

<p><strong>Example:</strong> Pull from main branch.<br />
<strong>Note:</strong> <a href="https://github.com/cookscodeinc/nutri-matic">Nutri-Matic</a> is needed in active python environment.</p>

<ol>
  <li>Pull Project with cookiecutter command:</li>
</ol>

<div class="language-shell highlighter-rouge"><div class="highlight"><pre class="highlight"><code><span class="nv">$ </span>cookiecutter git@github.com:cookscodeinc/python3-cookiecutter.git <span class="se">\</span>
	<span class="nt">--no-input</span> <span class="se">\</span>
	<span class="nv">project_name</span><span class="o">=</span><span class="s2">"test-project"</span>  
</code></pre></div></div>

<p><strong>Example:</strong> Pull from develop branch.</p>

<ol>
  <li>Pull code from development branch while testing updates.</li>
</ol>

<div class="language-shell highlighter-rouge"><div class="highlight"><pre class="highlight"><code><span class="nv">$ </span>cookiecutter git@github.com:cookscodeinc/python3-cookiecutter.git <span class="se">\</span>
	  <span class="nt">--checkout</span> develop <span class="se">\</span>
	  <span class="nt">--no-input</span> <span class="se">\</span>
	  <span class="nv">project_name</span><span class="o">=</span><span class="s2">"test-project"</span>
</code></pre></div></div>
<p>replace <code class="language-plaintext highlighter-rouge">test-project</code> or any of the other variables with real context configuration variables:</p>

<p><strong>Note:</strong> replace <code class="language-plaintext highlighter-rouge">test-project</code> or any of the other variables with real context configuration variables.</p>

<hr />

<h2 id="-getting-started">🌱 Getting Started</h2>

<ul>
  <li><a href="https://cookscodeinc.github.io/python3-cookiecutter/manual/setup-guide/requirements">Requirements</a></li>
  <li><a href="https://cookscodeinc.github.io/python3-cookiecutter/manual/introduction/installation-guide">Installation guide</a></li>
</ul>

<h3 id="cla-check-in-generated-projects">CLA check in generated projects</h3>

<p>A project generated with the <code class="language-plaintext highlighter-rouge">CLA</code> contribution model starts with two checks:</p>

<ul>
  <li><code class="language-plaintext highlighter-rouge">.github/workflows/cla.yml</code> runs CLA Assistant on GitHub.</li>
  <li><code class="language-plaintext highlighter-rouge">.forgejo/workflows/cla.yml</code> applies the same rule on a Forgejo server. GitHub ignores it.</li>
</ul>

<p>The Forgejo check needs a runner with the label <code class="language-plaintext highlighter-rouge">docker</code> whose image has Python 3, and no settings.
A server’s runner can set <code class="language-plaintext highlighter-rouge">COOKSCODEINC_FORGEJO_URL</code> (the server’s address as jobs reach it) and
<code class="language-plaintext highlighter-rouge">COOKSCODEINC_CLA_ACCOUNTS</code> (its accounts and its own allowlist); the file describes both.</p>

<p>Forgejo runs <code class="language-plaintext highlighter-rouge">.github/workflows</code> only while a project has no <code class="language-plaintext highlighter-rouge">.forgejo/workflows</code>. To run the other
generated checks on Forgejo, copy them to <code class="language-plaintext highlighter-rouge">.forgejo/workflows</code>, all except <code class="language-plaintext highlighter-rouge">cla.yml</code>: the copy would
replace the Forgejo check, which has the same name. They need a runner with the labels they name
(<code class="language-plaintext highlighter-rouge">ubuntu-latest</code>, <code class="language-plaintext highlighter-rouge">ubuntu-24.04</code>); leave out the Pages and release workflows, which only GitHub can run.</p>

<p>Push the first commit to both <code class="language-plaintext highlighter-rouge">main</code> and <code class="language-plaintext highlighter-rouge">develop</code>, so that pull requests into either one are checked.
Require <code class="language-plaintext highlighter-rouge">cla / cla (pull_request)</code> in the branch protection of <code class="language-plaintext highlighter-rouge">main</code> and <code class="language-plaintext highlighter-rouge">develop</code>; until then a red or
waiting check does not stop a merge.</p>

<p>To sign: read <code class="language-plaintext highlighter-rouge">cla/v2/agreement.md</code> and post its signing sentence as a comment on the pull request. Forgejo
does not record that comment by itself: a maintainer checks it, adds the account name to
<code class="language-plaintext highlighter-rouge">cla/v2/signatures.json</code> on the <code class="language-plaintext highlighter-rouge">cla-signatures</code> branch and runs this check again. The file has the form
<code class="language-plaintext highlighter-rouge">{"signedContributors": [{"name": "account"}]}</code>.</p>

<p>Account names on Forgejo and on GitHub are one list. A maintainer whose Forgejo name differs must be covered
before that maintainer’s first push: set <code class="language-plaintext highlighter-rouge">COOKSCODEINC_CLA_ACCOUNTS</code> on the runner (<code class="language-plaintext highlighter-rouge">local</code> maps a Forgejo
account to the name in the CLA files), or have the name added to <code class="language-plaintext highlighter-rouge">allowlist:</code> in <code class="language-plaintext highlighter-rouge">.github/workflows/cla.yml</code>,
which lets the GitHub account of that name through too. That list is read from the branch the pull request goes
into, so a pull request that adds its own author is refused. On a server where anybody can register, a name that
is allowed or has signed can be taken by somebody else.</p>

<p>An author whom Forgejo trusts to run workflows can change the check inside their own pull request: review
<code class="language-plaintext highlighter-rouge">.forgejo/workflows/cla.yml</code> in every pull request that touches it.</p>

<h2 id="-documentation">📚 Documentation</h2>

<p>The python3-cookiecutter documentation is available at <a href="https://cookscodeinc.github.io/python3-cookiecutter">docs</a>.</p>

<h2 id="-contributing">🤝 Contributing</h2>

<p>If you’re interested in contributing to the python3-cookiecutter project:</p>
<ul>
  <li>Start by reading the <a href="https://cookscodeinc.github.io/python3-cookiecutter/manual/developer-resources/contribute">contributing guide</a>.</li>
  <li>Learn how to setup your local environment, in our <a href="https://cookscodeinc.github.io/python3-cookiecutter/manual/contribute/developer-guide">developer guide</a>.</li>
  <li>Look through our <a href="https://cookscodeinc.github.io/python3-cookiecutter/manual/contribute/style-guides/index">style guide</a>.</li>
</ul>

<hr />

<h2 id="-authors-notes">🍹 Authors Notes</h2>

<ol>
  <li>This code currently works with cookiecutter (V2.6) from PyPi’s repositories.</li>
</ol>

<h2 id="️-license">⚖️ License</h2>

<p>Copyright (c) 2025-2026, Jared W. Cook</p>

<p>This project is licensed under the <strong>AGPL-3.0-or-later License</strong>.<br />
See the <a href="https://github.com/cookscodeinc/python3-cookiecutter/blob/main/LICENSE.md">LICENSE</a> file for the full license text.</p>

<p>This code is also available under a commercial licence from Cook's Code, Inc.: contact@cookscodeinc.com.</p>

<p>SPDX-License-Identifier: AGPL-3.0-or-later</p>

<hr />

<!--
1. [Organizing cookiecutters in directories](https://cookiecutter.readthedocs.io/en/latest/advanced/directories.html#organizing-cookiecutters-in-directories)  
   * Add freecad paths for freecad projects.  
   * etc.  
2. Create python repository to make it easy to swap nested vars but might eventually use newer version of cookiecutter from pypi.  
3. Update configuration file to include or disclude the Dockerfile (Only needed for a webapp)
4. Create separate repo to utilize cookiecutter 1.7 with custom json config in order to update pyproject.toml variables in 'config' variable.  

-->

<h2 id="local-development">Local development</h2>

<p>With Docker and the Compose plugin installed, run from the repository root:</p>

<div class="language-bash highlighter-rouge"><div class="highlight"><pre class="highlight"><code>make <span class="nt">-C</span> docs/jekyll run
</code></pre></div></div>

<p>Open <a href="http://localhost:4000/python3-cookiecutter/">http://localhost:4000/python3-cookiecutter/</a>.
The preview uses Ruby 3.3 in a container, mounts the site source read-only,
and reloads the browser when files change. No host Ruby is required.
The container uses your local user and group IDs to read private checkouts
without changing file permissions.
The first image build installs the gems; the pinned remote theme requires
network access. Existing Gemfile.lock dependencies are preserved. For a
new site without a lockfile, gems are resolved inside the image.</p>

<p>Press Ctrl+C to stop the server, or use <code class="language-plaintext highlighter-rouge">make -C docs/jekyll stop</code> to remove its container
and network. Stop one preview before starting another on the same ports.
For native development with Ruby 3.3, use <code class="language-plaintext highlighter-rouge">make -C docs/jekyll ruby-install</code> and
<code class="language-plaintext highlighter-rouge">make -C docs/jekyll jekyll-serve</code>.</p>

<h2 id="reviewed-release-preparation">Reviewed release preparation</h2>

<p>New Python projects include the shared package verification tools and a
read-only Release Preparation workflow. A production candidate contains
the wheel, source distribution, complete release manifest and SHA-256
checksums; the workflow never publishes to a registry.</p>

<p>From a clean checkout with the development dependencies installed:</p>

<div class="language-shell highlighter-rouge"><div class="highlight"><pre class="highlight"><code><span class="nv">RELEASE_OUTPUT</span><span class="o">=</span><span class="s2">"</span><span class="si">$(</span><span class="nb">mktemp</span> <span class="nt">-d</span><span class="si">)</span><span class="s2">/candidate"</span> make package-python
</code></pre></div></div>

<p>To propose a version change on a numbered feature branch, provide the
verified published commit and version, then export a patch:</p>

<div class="language-shell highlighter-rouge"><div class="highlight"><pre class="highlight"><code><span class="nb">export </span><span class="nv">RELEASE_BASELINE</span><span class="o">=</span><span class="s2">"&lt;verified published commit&gt;"</span>
<span class="nb">export </span><span class="nv">PUBLISHED_VERSION</span><span class="o">=</span><span class="s2">"&lt;verified published version&gt;"</span>
make release-plan
<span class="nv">RELEASE_OUTPUT</span><span class="o">=</span><span class="s2">"</span><span class="si">$(</span><span class="nb">mktemp</span> <span class="nt">-d</span><span class="si">)</span><span class="s2">/prepared"</span> make release-prepare
</code></pre></div></div>

<p>The version selectors cover package metadata and the documentation that
was generated. Direct publication, upload, tagging and version-bump commands
are disabled in generated projects. Publication requires separate
configuration and approval. The current build dependencies are not locked.</p>

<h2 id="generator-source-release-preparation">Generator source release preparation</h2>

<p>The generator itself has a separate read-only source package workflow.
Use <code class="language-plaintext highlighter-rouge">make release-plan</code>, <code class="language-plaintext highlighter-rouge">make release-prepare</code> and <code class="language-plaintext highlighter-rouge">make package-source</code>
at the generator root. See <code class="language-plaintext highlighter-rouge">docs/release-cycle.md</code> in the generator
repository for the exact baseline, output directory and checksum checks.
This does not publish packages or modify a generated project’s version.</p>
