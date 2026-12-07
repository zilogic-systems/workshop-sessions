#!/usr/bin/env python3
"""Render a Jinja2 template with one or more quiz YAML files.

    python3 render.py [--title TITLE] TEMPLATE DATA.yml [DATA2.yml ...]

With one file it works like `jinja2 TEMPLATE DATA.yml`. With several files the questions of all the files
are combined, in the order given, into one `questions` list, so one questions/key document can be built from
many YAML files. The header (title, info, ...) comes from the first file, unless --title is given.

A quiz YAML file has two documents:

    title: ...            <- document 1: header, each key becomes a template variable
    info: ...
    ---
    - question: ...       <- document 2: the list of questions, available as `questions`

A single-document file with a `questions:` key works too.

quiz.yaml lists combined documents; each one is built from several quiz YAML files:

    documents:
      - id: any-name                    # gives any-name.asciidoc and any-name-key.asciidoc
        title: Title of the document
        sources: [first.yml, second.yml]
"""
import argparse, os, sys
import yaml
from jinja2 import Environment, FileSystemLoader

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('template')
ap.add_argument('data', nargs='+', metavar='DATA.yml')
ap.add_argument('--title', help='document title (default: title of the first file, or all titles joined with " + ")')
args = ap.parse_args()

ctx, questions, titles, used = {}, [], [], {}
for n, path in enumerate(args.data):
    these = []                                      # the questions of this file
    for doc in yaml.safe_load_all(open(path, encoding='utf-8')):
        if isinstance(doc, dict):
            doc = dict(doc)
            these += doc.pop('questions', None) or []
            if doc.get('title'): titles.append(str(doc['title']))
            if n == 0: ctx.update(doc)
        elif isinstance(doc, list):
            these += doc
    for q in these:                                 # titles tie the key to the questions, so they must be unique
        t = q.get('title')
        if t is not None and t in used:
            sys.exit(f'render.py: question title "{t}" in {path} is already used in {used[t]}')
        used[t] = path
    questions += these
ctx['questions'] = questions
if args.title: ctx['title'] = args.title
elif len(args.data) > 1 and titles: ctx['title'] = ' + '.join(titles)

env = Environment(loader=FileSystemLoader(os.path.dirname(os.path.abspath(args.template))), keep_trailing_newline=True)
sys.stdout.reconfigure(encoding='utf-8')
sys.stdout.write(env.get_template(os.path.basename(args.template)).render(**ctx))
