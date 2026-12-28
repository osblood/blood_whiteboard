# blood_whiteboard: a contract of its own, services/blood_whiteboard. It does what hero_whiteboard does, and more.
NAME     = blood_whiteboard

##@ The integration test
.PHONY: tools
tools: gen ## Its client, in target/work
	@$(BLOOD) build --dev work.main -o target/work

##@ The whiteboard in a window (desktop/)
.PHONY: app app-run app-test
app: libs ## The window, in target/whiteboard_app
	@mkdir -p target
	@$(BLOOD) build whiteboard_app.main -o target/whiteboard_app.new && mv -f target/whiteboard_app.new target/whiteboard_app

app-run: app ## Build it and open it. The server must run: make run
	@target/whiteboard_app

app-test: app ## The main work in the window, on the real server, off the screen. PICTURES=<folder> keeps what it saw
	@$(MAKE) --no-print-directory -C $(BLOOD_LIB) build-mcp
	@desktop/test/window_test.py target/whiteboard_app $(PICTURES)
