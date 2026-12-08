# Browser Automation Guide

Skills that inspect live postings or assist with application forms (`apply`, `referral-scan`, `find-jobs`) adapt to whichever browser runtime is active in the current assistant:

- **Antigravity built-in browser subagent:** Delegate live page navigation, form scanning, and approved form filling to the `browser` subagent (`invoke_subagent` with `TypeName: "browser"` and `send_message` to reuse the same open tab).
- **Claude in Chrome (`mcp__claude-in-chrome__*`):** Uses the user's local Chrome profile and existing sessions.
- **Claude Desktop built-in browser (`mcp__Claude_Browser__*` / `mcp__remote-devices__Claude_Browser__*`):** Uses the desktop browser pane.

If no browser tool is available in the session, fall back to web search/fetch for reading postings and generate a **copilot sheet** (`copilot-sheet.md`) with every answer and file path so the user can fill the form manually.

## Session Hygiene
- Open a fresh tab for each portal workflow and work on **one portal tab at a time** so overlapping navigations never overwrite an in-progress form.
- Never trigger or auto-dismiss JavaScript `alert`/`confirm` dialogs silently.

## File Uploads
- **Antigravity `browser` subagent:** Stage the approved file from `DATA_DIR/output/...` into `<Artifact Directory Path>/browser_sandbox/uploads/<filename>` and pass the bare `<filename>` to the subagent for file-chooser upload. Never pass arbitrary workspace paths directly.
- **Claude in Chrome:** Use `file_upload` only after the user approves the fill plan.
- **Built-in panes without upload support:** Print the exact local path to the tailored PDF/DOCX and let the user attach the file manually.

## Page Reading Rules
- Some ATS portals (Workday, SuccessFactors, Darwinbox) mount fields dynamically as they enter the viewport — scroll top-to-bottom and re-scan at each viewport stop.
- Cross-origin iframes (Greenhouse embeds, some Zoho Recruit / Keka widgets): extract the iframe `src` and navigate directly to that URL so fields render top-level.

## When to Pause and Ask the User
- Any element interaction fails 2–3 times or navigation redirects unexpectedly.
- A login screen, OTP check, CAPTCHA/bot gate, account registration, or legal terms agreement appears — always let the user complete it directly, then resume.
