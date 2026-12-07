# Browser Use

Skills that open pages (apply, referral-scan, sometimes find-jobs) work with whichever browser tools the session has:

- **Claude in Chrome** (`mcp__claude-in-chrome__*`): the user's real Chrome with their own sign-ins.
- **Built-in browser** (`mcp__Claude_Browser__*` or `mcp__remote-devices__Claude_Browser__*`): the browser pane in the Claude desktop app.

If the tools are deferred, load the whole set needed in ONE tool search call. Prefer the browser the user prefers; otherwise the first available. If none is available, say so, and fall back to web fetch for reading pages and to "copilot mode" for applications (prepare every answer and file; the user fills the form).

Startup: get tab context → open a NEW tab → navigate. Never reuse a tab from another session. Don't click anything that opens a JavaScript alert/confirm dialog.

## File uploads
The built-in browser pane has no file-upload tool. If a file-upload tool exists (e.g. `file_upload` in Claude in Chrome), use it for resume/cover-letter fields **after** the user approves the fill plan. Otherwise list the file path and let the user upload manually. Files must come from `DATA_DIR/output/...`; if the browser runs on the user's computer and the file is only in the cloud workspace, send the file to the user first and ask them to upload it.

## Reading pages
- `get_page_text` / `read_page` for content; `find` for elements not in the interactive tree.
- Some ATS forms render only what is in the viewport (Workday, SuccessFactors, Darwinbox). Scroll top-to-bottom and read at each position.
- Cross-origin iframes (Greenhouse embeds, some Zoho/Keka widgets): extract the iframe's src with a small script and navigate to it directly so the form loads top-level.

## Stop and ask when
- A tool call fails 2–3 times on the same element, a page won't load, or the flow goes somewhere unexpected.
- A login, OTP, CAPTCHA, account creation or terms acceptance appears — the user does those.
