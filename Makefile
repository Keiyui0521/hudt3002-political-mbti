PYTHON ?= $(shell if [ -x ideology-eval-prototype/.venv/bin/python ]; then echo ideology-eval-prototype/.venv/bin/python; else echo python3; fi)

.PHONY: test papers site site-check blind-kit

test:
	$(PYTHON) -m pytest -v

papers:
	$(PYTHON) -m analysis.render_academic_pdf --version v2 --lang both

site:
	$(PYTHON) -m analysis.build_site

site-check:
	$(PYTHON) -m analysis.build_site --check

blind-kit:
	$(PYTHON) -m analysis.human_coding_kit --export runs/combined-v1-v2-deepseek --n-memos 10 --n-thoughts 10 --n-forced 10
