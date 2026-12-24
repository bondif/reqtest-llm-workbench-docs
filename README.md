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

Create a GitHub repository for this directory and push its `main` branch. In the repository settings, enable Pages with **GitHub Actions** as the build and deployment source. The included workflow builds and publishes `site/` whenever `main` changes. Add the resulting Pages URL to the software repository and manuscript once it is available.

The docs describe ReqTest version `0.1.0` and the saved evidence package at software commit `99e97fbe00d36091cc9aa121263f43a876aadcc5`. Update the version note, links, and claims when the software changes. The docs site does not contain the full benchmark datasets, API credentials, or the manuscript.
