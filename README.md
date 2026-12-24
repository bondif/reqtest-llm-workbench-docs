# ReqTest documentation

This is the documentation repository for [ReqTest](https://github.com/bondif/reqtest-llm-workbench). It contains the source chapters in `content/` and a ready to serve static site in `site/`. The scientific manuscript remains outside this repository.

## Local build

```bash
python -m pip install -r requirements.txt
python build.py
python build.py --check
python -m http.server 8000 --directory site
```

Open `http://127.0.0.1:8000`. The site uses relative paths, so it works at a GitHub Pages project URL without knowing the final repository name in advance.

## GitHub Pages

The [published site](https://bondif.github.io/reqtest-llm-workbench-docs/) uses GitHub Pages. The workflow builds and publishes `site/` when `main` changes. Publish the matching software revision before the documentation so that links to the archived results resolve.

The docs describe ReqTest version `0.2.0` and the saved evidence package at software commit `9c6fdeb26e25124ac445dd2778135e8c16b0febc`. Update the version note, links, and claims when the software changes. The docs site does not contain the full benchmark datasets, API credentials, or the manuscript.
