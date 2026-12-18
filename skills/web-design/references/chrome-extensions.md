---
name: chrome-extensions
description: Build, debug, and publish Chrome Manifest V3 extensions.
---

# Chrome Extensions

Build production-quality Chrome extensions using Manifest V3 and publish them to the Chrome Web Store.

## Routing table

| Ask / when | Load |
|---|---|
| Mandatory rules 1-5: icons, side panel trigger, sandboxed code execution, `tabs` for `tab.url`, async/await | `references/chrome-extensions/rules-1-5-manifest-and-core-apis.md` |
| Mandatory rules 6-10: content-script batching, ephemeral service workers, chrome.identity, context-menu feedback, Prompt API | `references/chrome-extensions/rules-6-10-workers-content-and-identity.md` |
| Mandatory rules 11-14: `action` in manifest, `activeTab` gestures, DevTools panel paths, offscreen restrictions | `references/chrome-extensions/rules-11-14-action-devtools-offscreen.md` |
| Mandatory rules 15-20: image refs, tab capture locking, `desktopCapture`, user scripts, `chrome.windows`, `permissions.request()` gesture | `references/chrome-extensions/rules-15-20-media-userscripts-windows.md` |
| Publishing to the Chrome Web Store: when to create/update `CHROMEWEBSTORE.md`, how to fill it out | `references/chrome-extensions/part2-chromewebstore-workflow.md` |
| CHROMEWEBSTORE.md sections, pre-publish checklist, store listing copy guidelines | `references/chrome-extensions/part2-listing-and-checklist.md` |
| Final verification before delivering an extension | `references/chrome-extensions/output-checklist.md` |

### Always Manifest V3

Never generate Manifest V2 code.
- `background.service_worker` not `background.scripts`
- `chrome.action` not `chrome.browserAction`
- `chrome.scripting.executeScript` not `chrome.tabs.executeScript`
- `host_permissions` is separate from `permissions`
- No inline scripts in HTML — use `<script src="file.js">`
- No inline event handlers — use `addEventListener`

---

## Reference Files

For detailed API patterns and publishing guidance, read the relevant file BEFORE writing code or content:

| Topic | Reference |
|-------|-----------|
| Permissions | `references/chrome-extensions/extensions/permissions.md` |
| Side panels | `references/chrome-extensions/extensions/side-panel.md` |
| Content scripts & DOM | `references/chrome-extensions/extensions/content-scripts.md` |
| Popups | `references/chrome-extensions/extensions/popup-ui.md` |
| Service worker lifetime | `references/chrome-extensions/extensions/service-worker.md` |
| Code execution & CSP | `references/chrome-extensions/extensions/csp-sandbox.md` |
| API calls | `references/chrome-extensions/extensions/api-calling.md` |
| Declarative Net Request | `references/chrome-extensions/extensions/declarative-net-request.md` |
| Chrome Prompt API | `references/chrome-extensions/extensions/prompt-api.md` |
| DevTools panels | `references/chrome-extensions/extensions/devtools.md` |
| Authentication | `references/chrome-extensions/extensions/auth-identity.md` |
| Context menus | `references/chrome-extensions/extensions/context-menus.md` |
| Omnibox | `references/chrome-extensions/extensions/omnibox.md` |
| Storage | `references/chrome-extensions/extensions/storage.md` |
| Tab & window management | `references/chrome-extensions/extensions/tab-management.md` |
| Tab/desktop capture | `references/chrome-extensions/extensions/media-capture.md` |
| User scripts | `references/chrome-extensions/extensions/user-scripts.md` |
| Message passing | `references/chrome-extensions/extensions/message-passing.md` |
| Icons | `references/chrome-extensions/extensions/icons.md` |
| CHROMEWEBSTORE.md template | `references/chrome-extensions/webstore/chromewebstore-template.md` |
| Privacy policy guidance | `references/chrome-extensions/webstore/privacy-policy.md` |
| Pre-publish review checklist | `references/chrome-extensions/webstore/review-checklist.md` |
| Store listing tips & rejections | `references/chrome-extensions/webstore/store-listing.md` |

## Always

- Never generate Manifest V2 code; every manifest is Manifest V3.
- If you reference an icon/image file, the file must exist — or omit the reference.
- `references/...` files in the Reference Files table above hold the detailed API patterns; read the relevant one BEFORE writing code.
