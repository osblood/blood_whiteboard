# blood_whiteboard: a contract of its own, services/blood_whiteboard. It does what hero_whiteboard does, and more.
# The two programs: hboard (the server and the command line, folder server/) and hboard_ui (the window
# only, folder ui/). The service keeps the name blood_whiteboard.
NAME     = hboard
CONTRACT = blood_whiteboard

##@ The integration test
.PHONY: tools
tools: gen ## Its client, in target/work
	@$(BLOOD) build --dev work.main -o target/work

##@ The whiteboard in a window (ui/)
.PHONY: ui ui-run ui-test install-ui
ui: libs ## The window, in target/hboard_ui
	@mkdir -p target
	@$(BLOOD_LIB)/scripts/build_window.py hboard_ui.main target/hboard_ui.new && mv -f target/hboard_ui.new target/hboard_ui

# The build farm makes `release` and then this one, and takes the programs that stand in target/.
.PHONY: app
app: ui

install-ui: ui ## Build the window and put it in ~/hero/bin, as hboard_ui
	@mkdir -p $(BIN) && cp target/hboard_ui $(BIN)/hboard_ui.new && mv -f $(BIN)/hboard_ui.new $(BIN)/hboard_ui

# `make install` puts both programs there: the standard recipe does hboard, this adds hboard_ui.
install: install-ui

ui-run: ui ## Build it and open it. The server must run: make run
	@target/hboard_ui

ui-test: ui ## The main work in the window, on the real server, off the screen. PICTURES=<folder> keeps what it saw
	@$(MAKE) --no-print-directory -C $(BLOOD_LIB) build-mcp
	@ui/test/window_test.py target/hboard_ui $(PICTURES)
