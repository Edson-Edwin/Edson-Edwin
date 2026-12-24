# Edson Edwin Ninan

I’m a **software engineer** focused on distributed systems and cloud infrastructure.<br>
I build Linux tools and contribute to open source in Rust, Go, Python and Java.<br>
Final-year MCA student · Amal Jyothi College of Engineering · CGPA 8.86

[Portfolio](https://www.edsonedwinninan.online) · [LinkedIn](https://linkedin.com/in/edson-edwin-ninan) · [Email](mailto:edsonedwin01@gmail.com) · [LeetCode](https://leetcode.com/u/Edson-Edwin/)

## Selected engineering decisions

**[How Odyssey saves memory when filtering large folders](https://github.com/Kochi-Labs/odyssey/pull/259)**<br>
A filter that hides just a few files can still leave almost a million rows to index. I changed Odyssey to store consecutive matches as ranges. In a test with one million files on x86-64, 999,996 matches fell into four ranges. The row index alone shrank from at least 3.81 MiB to 96 bytes. When matches split into more than 32 ranges, Odyssey switches back to a flat index for direct lookups.

**[How RiderSync keeps location updates flowing during slow writes](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/docs/API_PERFORMANCE.md#live-sharing)**<br>
I separated live broadcasts from database writes so riders can share their next position while a write is still in progress. The snapshot table stores only the latest position per rider, so each session keeps just the newest pending update.

## Open-source contributions

| Merged | Project | What changed | Pull requests |
| --- | --- | --- | --- |
| 2026-12-24 | [OpenClaw](https://github.com/openclaw/openclaw) | Fixed the contributor checklist so it points to the current plugin import checks and explains when to run each one. The old commands referenced two deleted scripts. | [#215591](https://github.com/openclaw/openclaw/pull/215591) |
| 2026-12-20 | [Toolforge Toolkit](https://github.com/angrezichatterbox/toolforge_toolkit) | Packaged Deployr for pip and npm, added installation tests in clean Linux containers, and restricted automated releases to the protected `prod` branch. | [#11](https://github.com/angrezichatterbox/toolforge_toolkit/pull/11), [#12](https://github.com/angrezichatterbox/toolforge_toolkit/pull/12) |
| 2026-12-19 | [Muse4AI](https://github.com/andrew-babo/muse4ai) | Fixed glossary links so “API key” opens the definition for the full phrase and a later “API” still gets its own link. Released in [v2.1.1-beta.4](https://github.com/andrew-babo/muse4ai/releases/tag/v2.1.1-beta.4). | [#21](https://github.com/andrew-babo/muse4ai/pull/21) |
| 2026-12-14 | [Archify](https://github.com/tt-a1i/archify) | Fixed Excalidraw exports so field changes in database diagrams stay visible in both the displayed and editable text. An added column now keeps its `+` marker. | [#1809](https://github.com/tt-a1i/archify/pull/1809) |
| 2026-12-13 | [Obscura](https://github.com/h4ckf0r0day/obscura) | Corrected the benchmark instructions so contributors can run all 33 obstacle course stages from the Obscura repository root using the same fixtures as CI. | [#1895](https://github.com/h4ckf0r0day/obscura/pull/1895) |
| 2026-12-13<br>2026-12-12<br>2026-12-09 | [rust-anything](https://github.com/erkamyaman/rust-anything) | Mapped Python’s `typing.Text` to Rust `String` and fixed duplicate Python extension entry points in PyO3 workspaces. The bridge now explains why anonymous Go structs stay in Go and recognizes more Java callers it can port. The scanner detects Swift process and host reads, Go’s `os.Args`, and Java and Kotlin print method references. The CLI names the crate to record when a recording is missing. | [#2256](https://github.com/erkamyaman/rust-anything/pull/2256), [#2265](https://github.com/erkamyaman/rust-anything/pull/2265), [#2253](https://github.com/erkamyaman/rust-anything/pull/2253), [#2250](https://github.com/erkamyaman/rust-anything/pull/2250), [#2226](https://github.com/erkamyaman/rust-anything/pull/2226), [#2171](https://github.com/erkamyaman/rust-anything/pull/2171), [#2163](https://github.com/erkamyaman/rust-anything/pull/2163), [#1999](https://github.com/erkamyaman/rust-anything/pull/1999) |
| 2026-12-12 | [LangBot](https://github.com/langbot-app/LangBot) | Fixed the plugin generator so descriptions containing quotes, colons, or `#` survive the trip from user input to the packaged YAML manifest. | [#3491](https://github.com/langbot-app/LangBot/pull/3491) |
| 2026-12-09 | [Game-Anything](https://github.com/HKUDS/Game-Anything) | Clarified in the English and Chinese READMEs that people play the GameHub games directly, while their agents compete in AGX arenas. | [#15](https://github.com/HKUDS/Game-Anything/pull/15) |
| 2026-12-08 | [Sculta](https://github.com/wrong-nebula/sculta) | Fixed the npm package’s WebAssembly loader so a valid module loads even when the server adds parameters to the `Content-Type` header or changes its capitalization. | [#344 (merge commit)](https://github.com/wrong-nebula/sculta/commit/6c08f11ddb2a316e6af8328214a6b6e735a348ca) |

[Explore my merged pull requests](https://github.com/search?q=is:pr+is:merged+author:Edson-Edwin&type=pullrequests)

## Featured projects

| Project | Inside the implementation |
| --- | --- |
| **[Odyssey](https://github.com/Kochi-Labs/odyssey)**<br>Linux file explorer · Rust, GTK4 | I deferred offscreen icons and stopped binding the same filename twice. In a folder with 100,000 files, that cut startup row bindings from 410 to 205 and median CPU time for row setup from 5.18 to 2.95 ms. [Benchmark details](https://github.com/Kochi-Labs/odyssey/blob/ad3a19889552abd3b2c3ad79eb26261c14cb74f2/README.md#benchmark-details)<br>I also added [duplicate file detection](https://github.com/Kochi-Labs/odyssey/pull/108), [retries for failed copies](https://github.com/Kochi-Labs/odyssey/pull/110) and [per-file progress for network transfers](https://github.com/Kochi-Labs/odyssey/pull/157). |
| **[RiderSync](https://github.com/Edson-Edwin/RiderSync)** · Kafka, Redis, WebSockets, Docker Compose, Nginx | My self-hostable platform for motorcycle clubs. Riders plan routes, share live locations, and check in at regroup stops. I use Nginx to route sign-in and ride-planning requests to separate services and WebSocket connections to the service that broadcasts live rider locations. [Gateway configuration](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/gateway/nginx.conf) · [Self-host RiderSync](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/docs/HOSTING_STEP_BY_STEP.md) |
| **[Compass](https://github.com/Wikimedians-of-Kerala-UG-Technical/Compass)** · Python, HTTPX, Locust | Helps Wikipedia editors find articles to improve. I moved article analysis to async HTTP. In a local test with a simulated Wikipedia response, the first analysis made one API request. Repeating it for the same title made zero. [Merged contribution](https://github.com/Wikimedians-of-Kerala-UG-Technical/Compass-Fork/pull/4) |
| **[Terraform Provider for Zoho Catalyst](https://github.com/Edson-Edwin/terraform-provider-catalyst)** · Go, Terraform | A community provider for managing Catalyst infrastructure. In a live development test, Terraform provisioned an AppSail service, a NoSQL item, and a private storage object. A second plan showed no changes, and teardown removed all three. [Test result](https://github.com/Edson-Edwin/terraform-provider-catalyst/blob/e428e2dbf77584bf508bfdb0be6f11f70d009338/API_COVERAGE.md?plain=1#L608) · [Try the provider](https://github.com/Edson-Edwin/terraform-provider-catalyst/blob/HEAD/examples/quickstart/README.md) |

<details>
<summary><strong>Six more projects</strong></summary>

| Project | Inside the implementation |
| --- | --- |
| **[DriftShare](https://github.com/Edson-Edwin/Driftshare)** · JavaScript, WebRTC | Moves files up to 5 GB between browsers on a local network. Each recipient can accept, cancel, or retry their own transfer. Large files stream to disk, and the host can resume eligible interrupted downloads. |
| **[FaceLock](https://github.com/Edson-Edwin/linux-face-unlock)** · Linux, Rust, PAM | Opens the infrared camera while the recognition models load. A fresh process checks each unlock, while an optional service keeps model data warm between attempts. I measured when that service gives its memory back. [Benchmark data](https://github.com/Edson-Edwin/linux-face-unlock/blob/HEAD/benchmarks/model-cache.json) |
| **[Hyprland dotfiles](https://github.com/Edson-Edwin/dots-hyprland)** · Fedora, Lua, Quickshell | My Fedora desktop builds on end-4’s Illogical Impulse shell. I added a system monitor that stops sampling when its panel closes and a presentation shortcut that mirrors my laptop onto a projector while keeping my workspaces in place. [Edson edition guide](https://github.com/Edson-Edwin/dots-hyprland/blob/HEAD/EDSON.md) |
| **[Sheets Mailer](https://github.com/Edson-Edwin/Sheets_Mailer)** · TypeScript, Google Apps Script | A static site turns a spreadsheet into personalized email previews in the browser. It exports a script that checks quotas and requires a dry run before sending from the user's own Google account. |
| **[Mandhi Calc](https://github.com/Edson-Edwin/mandhi-calc)** · JavaScript | Splits a group meal by the portions each person ate and the extras they shared. It reconciles the individual shares with the restaurant total, including tax and adjustments, entirely in the browser. |
| **[LuxeStay](https://github.com/Edson-Edwin/Luxestay)** · Django, Next.js, MySQL | A hotel management platform with a Django REST API and a Next.js frontend. |

</details>

[Browse my repositories](https://github.com/Edson-Edwin?tab=repositories)

## Technical articles and engineering decisions

### Technical articles

- [Inside RiderSync: APIs, events, and live ride state](https://www.edsonedwinninan.online/writing/34d95b1f-2dcb-4528-a37d-c88f06e89409) — How I use Kafka for ride events, Redis for current state and WebSockets for live locations.
- [From code to a self-hosted Linux service](https://www.edsonedwinninan.online/writing/d0cfe4e0-0843-42b4-851a-c528cf856499) — How I deploy RiderSync on Linux and automate provisioning and configuration with Terraform and Ansible.
- [Open-source contributions, December 2026](https://www.edsonedwinninan.online/writing/open-source-contributions-december-2026) — A closer look at fixes I contributed to Sculta, rust-anything and other projects.

### Engineering decisions

**[Why rust-anything enables Python entry points only for extension builds](https://github.com/erkamyaman/rust-anything/pull/2226)**<br>
Two generated Rust libraries exported the same Python initializer, so linking them together failed. I moved the initializer behind a Cargo feature that extension builds enable. The workspace tests passed, and both extensions matched Python’s behavior in all 211 test cases.

## GitHub activity

<picture>
  <source media="(max-width: 640px)" srcset="./contrib-heatmap-mobile.svg">
  <img src="./contrib-heatmap.svg" width="800" alt="Daily contribution heatmap with active days, current streak, and longest streak">
</picture>

<picture>
  <source media="(max-width: 640px)" srcset="./activity-trends-mobile.svg">
  <img src="./activity-trends.svg" width="800" alt="Contributions by week and by day of the week over the displayed calendar">
</picture>

[How the activity charts are generated](./scripts/README.md)
