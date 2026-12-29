# blood_whiteboard: a contract of its own, services/blood_whiteboard. It does what hero_whiteboard does, and more.
# The programs are hboard (the window) and hboard_server (the service, which keeps the name blood_whiteboard).
NAME     = hboard_server
CONTRACT = blood_whiteboard

##@ The integration test
.PHONY: tools
tools: gen ## Its client, in target/work
	@$(BLOOD) build --dev work.main -o target/work

##@ The whiteboard in a window (desktop/)
.PHONY: app app-run app-test install-app
app: libs ## The window, in target/whiteboard_app
	@mkdir -p target
	@$(BLOOD) build whiteboard_app.main -o target/whiteboard_app.new && mv -f target/whiteboard_app.new target/whiteboard_app

install-app: app ## Build the window and put it in ~/hero/bin, as hboard
	@mkdir -p $(BIN) && cp target/whiteboard_app $(BIN)/hboard.new && mv -f $(BIN)/hboard.new $(BIN)/hboard

# `make install` puts both there: the recipe in the Makefile does hboard_server.
install: install-app

app-run: app ## Build it and open it. The server must run: make run
	@target/whiteboard_app

app-test: app ## The main work in the window, on the real server, off the screen. PICTURES=<folder> keeps what it saw
	@$(MAKE) --no-print-directory -C $(BLOOD_LIB) build-mcp
	@desktop/test/window_test.py target/whiteboard_app $(PICTURES)
