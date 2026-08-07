<!-- Extracted from chapters/2/chapter2.tex:151-163 -->
<!-- Label: lst:ch2-creating-pinned-environment-uv -->
<!-- Caption: Creating a pinned environment with uv -->

# uv resolves and installs an order of magnitude faster than pip and,
# more importantly, produces a lockfile by default rather than as an
# afterthought.
uv venv --python 3.13
source .venv/bin/activate

uv add pandas pyarrow duckdb polars matplotlib seaborn
uv add --dev pytest pandera jupyterlab

# uv.lock is now the authoritative record of H_env. Commit it.
git add uv.lock pyproject.toml
