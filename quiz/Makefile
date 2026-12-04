-include ~/.zdeck
TOPDIR = ../

ZDECK_HOME ?= /usr/share/zdeck
ZDECK_CLASS = lecture

STYLE_CLASS = handout
STYLE_DIR ?= /usr/share/zdoc

.DEFAULT_GOAL := all
.DELETE_ON_ERROR:


ifeq ($(wildcard quiz.yaml),)
    $(error Custom Error: quiz.yaml is missing. See sample-configs/ for examples.)
endif

# Combined documents (several .yml files -> one questions file and one key file) are described in
# documents.yaml. render.py turns that into documents.mk: one rule per document, plus combined_adoc.
quiz.mk: quiz.yaml render.py
	python3 render.py --make quiz.yaml > $@

# a mistake in quiz.yaml stops the build with render.py's message; without the file there are just no combined documents
ifneq ($(wildcard quiz.yaml),)
include quiz.mk
endif

# from every .asciidoc the slides rules at the end build .pdf and .html
quiz_adoc = $(combined_adoc)
quiz_pdf  = $(quiz_adoc:.asciidoc=.pdf)
quiz_html = $(quiz_adoc:.asciidoc=.html)

all: $(quiz_adoc) $(quiz_pdf) $(quiz_html)

# only the AsciiDoc, no slide toolchain needed
adoc: $(quiz_adoc)

# clean       removes the generated pdf and html
# clean-adoc  removes the AsciiDoc generated from the .yml files (and quiz.mk)
# distclean   removes both
clean:
	rm -f *.pdf
	rm -f *.html

clean-adoc:
	rm -f $(quiz_adoc) quiz.mk

distclean: clean clean-adoc

.PHONY: all adoc clean clean-adoc distclean

# one .yml -> its own documents
%.asciidoc: %.yml questions.tmpl render.py
	python3 render.py questions.tmpl $< > $@

%-key.asciidoc: %.yml key.tmpl render.py
	python3 render.py key.tmpl $< > $@

-include $(STYLE_DIR)/Makefile.rules
-include $(ZDECK_HOME)/stylesheets/Makefile.rules
-include $(TOPDIR)/stylesheets/Makefile.zdeck.rules
