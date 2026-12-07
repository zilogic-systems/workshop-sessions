# Workshop Quiz

Builds multiple-choice quiz documents, each with a separate answer key, from the question files in
`sessions/`.

## Layout

    sessions/<session>.yml   questions for one session
    sample-configs/*.yaml            quiz configurations: which sessions go into which quiz document
    quiz.yaml                the configuration used by the build (a copy of one file from sample-configs/)
    questions.tmpl, key.tmpl templates for the questions document and the answer key
    make.py, render.py       build scripts for rule generation and rendering
    Makefile                 build targets

## Requirements

- Python 3 with Jinja2 and PyYAML: `pip install jinja2 pyyaml`
- For PDF and HTML output: the zdoc/zdeck toolchain (`asciidoc`, `xsltproc`, `fop`)

## Build

1. Create your own configuration OR choose a configuration from
   `sample-configs/` and copy it as `quiz.yaml`:

       cp sample-configs/yocto-workshop.yaml quiz.yaml

2. Build the quiz:

       make            # AsciiDoc, PDF and HTML
       make adoc       # AsciiDoc only, no zdoc/zdeck toolchain needed

Each document `<id>` listed in `quiz.yaml` produces `<id>.asciidoc` with the questions and
`<id>-key.asciidoc` with the answers, plus `.pdf` and `.html` versions when you run `make`.

## Switching to another configuration

Remove the files generated for the current configuration before copying the new one:

    make distclean
    cp sample-configs/internal-yocto.yaml quiz.yaml
    make

## Clean up

    make clean        # remove the PDF and HTML files
    make clean-adoc   # remove the generated AsciiDoc files
    make distclean    # remove both

## Adding questions or quizzes

- Add or edit questions in `sessions/<session>.yml`, using the existing files as examples.
- To create a new quiz, add a file to `config/` that lists the session files to include:

      documents:
        - id: review1
          title: Review 1
          sources:
            - sessions/autotools.yml
            - sessions/manual-rootfs.yml
