# The same file in every Blood repo with hlab.toml: change it in blood_lib/scripts/thin.mk. It has no rules.
# hlab.toml says what is in this repo, and hlab does the work: `hlab make` shows what there is.
# This is for who types `make`, and for the build machines, which look here for `release`, `check` and `test`.
HLAB_SH := $(or $(BLOOD_LIB),$(abspath $(dir $(lastword $(MAKEFILE_LIST)))../blood_lib))/scripts/hlab.sh
.DEFAULT_GOAL := help
.PHONY: help release build check test push
help:
	@$(HLAB_SH) make
release:
	@$(HLAB_SH) make release
build:
	@$(HLAB_SH) make build
check:
	@$(HLAB_SH) make check
test:
	@$(HLAB_SH) make test $(if $(FILTER),-k "$(FILTER)")
push:
	@$(HLAB_SH) make libs-pushed
	@$(if $(M),lab repo push -m "$(M)" --no-dependents,$(error say why: make push M='...'))
# All else, such as `make install`. A file with that name does not stop it.
Makefile: ;
%: FORCE
	@$(HLAB_SH) make $@
FORCE: ;
