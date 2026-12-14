# Edson Edwin Ninan

I’m a **software engineer** who loves figuring out what slows people down and building tools to help. I’m looking for a role where I can work directly with users, build the first version, and keep improving it after deployment.

I build microservices, automate cloud infrastructure, and explore ways to integrate AI into everyday workflows. One of my favorite problems in distributed systems is keeping an app responsive when one part slows down.

On **RiderSync**, my app for motorcycle clubs, a slow database write could delay the next live location update. I moved writes to a separate queue that keeps only the latest pending location, so riders can keep sharing their positions while the database catches up. [How RiderSync handles live tracking](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/docs/API_PERFORMANCE.md#live-sharing)

MCA · Amal Jyothi College of Engineering · CGPA 8.86

[Portfolio](https://www.edsonedwinninan.online) · [LinkedIn](https://linkedin.com/in/edson-edwin-ninan) · [Email](mailto:edsonedwin01@gmail.com) · [LeetCode](https://leetcode.com/u/Edson-Edwin/)

## Open-source projects I build

| Project | Inside the implementation |
| --- | --- |
| **[Odyssey](https://github.com/Kochi-Labs/odyssey)**<br>Linux file explorer · Rust, GTK4 | **Fastest of three file explorers tested on Fedora, listing 100,000 files in 0.42 s.** Dolphin took 2.48 s and Nautilus 4.17 s. All three medians measure launch to the full file count with a warm filesystem cache.<br>I added [duplicate file detection](https://github.com/Kochi-Labs/odyssey/pull/108) and [the option to retry only failed copies](https://github.com/Kochi-Labs/odyssey/pull/110).<br>Storing short filenames directly in directory entries and reusing a buffer cut allocations and reallocations from 200,804 to 21 in a separate 100,000-file scan. [Odyssey benchmarks](https://github.com/Kochi-Labs/odyssey/blob/17228f31a5312fc6a6daab64f0981ffd5fc811fa/README.md#benchmark-details) |
| **[RiderSync](https://github.com/Edson-Edwin/RiderSync)** · Docker Compose, Nginx | My self-hostable platform for motorcycle clubs. Riders plan routes, share live locations, and check in at regroup stops. I use Nginx to route sign-in and ride-planning requests to separate services and WebSocket connections to the service that broadcasts live rider locations. [Gateway configuration](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/gateway/nginx.conf) · [Self-host RiderSync](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/docs/HOSTING_STEP_BY_STEP.md) |
| **[Compass](https://github.com/Wikimedians-of-Kerala-UG-Technical/Compass)** · Python, HTTPX, Locust | Helps Wikipedia editors find articles to improve. I moved article analysis to async HTTP. In a local test with a simulated Wikipedia response, the first analysis made one API request. Repeating it for the same title made zero. [Merged contribution](https://github.com/Wikimedians-of-Kerala-UG-Technical/Compass-Fork/pull/4) |
| **[Terraform Provider for Zoho Catalyst](https://github.com/Edson-Edwin/terraform-provider-catalyst)** · Go, Terraform | A community provider for managing Catalyst infrastructure. In a live development test, Terraform provisioned an AppSail service, a NoSQL item, and a private storage object. A second plan showed no changes, and teardown removed all three. [Test result](https://github.com/Edson-Edwin/terraform-provider-catalyst/blob/e428e2dbf77584bf508bfdb0be6f11f70d009338/API_COVERAGE.md?plain=1#L608) · [Try the provider](https://github.com/Edson-Edwin/terraform-provider-catalyst/blob/HEAD/examples/quickstart/README.md) |

### More open-source projects

| Project | Inside the implementation |
| --- | --- |
| **[DriftShare](https://github.com/Edson-Edwin/Driftshare)** · JavaScript, WebRTC | Moves files up to 5 GB between browsers on a local network. Each recipient can accept, cancel, or retry their own transfer. Large files stream to disk, and the host can resume eligible interrupted downloads. |
| **[FaceLock](https://github.com/Edson-Edwin/linux-face-unlock)** · Linux, Rust, PAM | Opens the infrared camera while the recognition models load. A fresh process checks each unlock, while an optional service keeps model data warm between attempts. I measured when that service gives its memory back. [Benchmark data](https://github.com/Edson-Edwin/linux-face-unlock/blob/HEAD/benchmarks/model-cache.json) |
| **[Hyprland dotfiles](https://github.com/Edson-Edwin/dots-hyprland)** · Fedora, Lua, Quickshell | My Fedora desktop builds on end-4’s Illogical Impulse shell. I added a system monitor that stops sampling when its panel closes and a presentation shortcut that mirrors my laptop onto a projector while keeping my workspaces in place. [Edson edition guide](https://github.com/Edson-Edwin/dots-hyprland/blob/HEAD/EDSON.md) |
| **[Sheets Mailer](https://github.com/Edson-Edwin/Sheets_Mailer)** · TypeScript, Google Apps Script | A static site turns a spreadsheet into personalized email previews in the browser. It exports a script that checks quotas and requires a dry run before sending from the user's own Google account. |
| **[Mandhi Calc](https://github.com/Edson-Edwin/mandhi-calc)** · JavaScript | Splits a group meal by the portions each person ate and the extras they shared. It reconciles the individual shares with the restaurant total, including tax and adjustments, entirely in the browser. |

I also built **[LuxeStay](https://github.com/Edson-Edwin/Luxestay)**, a hotel management platform with a Django REST API, a Next.js frontend, and MySQL.

[Browse my repositories](https://github.com/Edson-Edwin?tab=repositories) · [Explore my merged pull requests](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AEdson-Edwin)

## Open-source contributions

### Selected merged contributions

| Merged | Project | What changed | Pull requests |
| --- | --- | --- | --- |
| 2026-12-13 | [Obscura](https://github.com/h4ckf0r0day/obscura)<br>41k ★ | Corrected the benchmark instructions so contributors can run all 33 obstacle course stages from the Obscura repository root using the same fixtures as CI. | [#1895](https://github.com/h4ckf0r0day/obscura/pull/1895) |
| 2026-12-13<br>2026-12-12<br>2026-12-09 | [rust-anything](https://github.com/erkamyaman/rust-anything)<br>16.5k ★ | Mapped Python’s `typing.Text` to Rust `String` and fixed duplicate Python extension entry points in PyO3 workspaces. The bridge now explains why anonymous Go structs stay in Go and recognizes more Java callers it can port. The scanner detects Swift process and host reads, Go’s `os.Args`, and Java and Kotlin print method references. The CLI names the crate to record when a recording is missing. | [#2256](https://github.com/erkamyaman/rust-anything/pull/2256), [#2265](https://github.com/erkamyaman/rust-anything/pull/2265), [#2253](https://github.com/erkamyaman/rust-anything/pull/2253), [#2250](https://github.com/erkamyaman/rust-anything/pull/2250), [#2226](https://github.com/erkamyaman/rust-anything/pull/2226), [#2171](https://github.com/erkamyaman/rust-anything/pull/2171), [#2163](https://github.com/erkamyaman/rust-anything/pull/2163), [#1999](https://github.com/erkamyaman/rust-anything/pull/1999) |
| 2026-12-12 | [LangBot](https://github.com/langbot-app/LangBot)<br>24.4k ★ | Fixed the plugin generator so descriptions containing quotes, colons, or `#` survive the trip from user input to the packaged YAML manifest. | [#3491](https://github.com/langbot-app/LangBot/pull/3491) |
| 2026-12-09 | [Game-Anything](https://github.com/HKUDS/Game-Anything)<br>6.9k ★ | Clarified in the English and Chinese READMEs that people play the GameHub games directly, while their agents compete in AGX arenas. | [#15](https://github.com/HKUDS/Game-Anything/pull/15) |
| 2026-12-08 | [Sculta](https://github.com/wrong-nebula/sculta)<br>22.7k ★ | Fixed the npm package’s WebAssembly loader so a valid module loads even when the server adds parameters to the `Content-Type` header or changes its capitalization. | [#344](https://github.com/wrong-nebula/sculta/pull/344) |

### Latest verified top-30 contributor positions

Checked on 13 December 2026. Ties follow GitHub’s list order.

| Project | Stars | Position by commits | Merged PRs |
| --- | --- | --- | --- |
| Game-Anything | 6.9k | [#10](https://github.com/HKUDS/Game-Anything/graphs/contributors?all=1) · 1 commit | [1](https://github.com/HKUDS/Game-Anything/pulls?q=is%3Apr+is%3Amerged+author%3AEdson-Edwin) |
| rust-anything | 16.5k | [#30](https://github.com/erkamyaman/rust-anything/graphs/contributors?all=1) · 8 commits | [8](https://github.com/erkamyaman/rust-anything/pulls?q=is%3Apr+is%3Amerged+author%3AEdson-Edwin) |

## GitHub activity

<picture>
  <source media="(max-width: 640px)" srcset="./contrib-heatmap-mobile.svg">
  <img src="./contrib-heatmap.svg" width="800" alt="Daily contribution heatmap with active days, current streak, and longest streak">
</picture>

<picture>
  <source media="(max-width: 640px)" srcset="./activity-trends-mobile.svg">
  <img src="./activity-trends.svg" width="800" alt="Contributions by week and by day of the week over the displayed calendar">
</picture>

### GitHub trophies

[![Edson's GitHub Profile Trophies across all available categories and ranks](https://trophy.ryglcloud.net/?username=Edson-Edwin&theme=darkhub&row=6&column=5&margin-w=6&margin-h=6)](https://github.com/ryo-ma/github-profile-trophy)

[View my GitHub achievements](https://github.com/Edson-Edwin?tab=achievements) · [How the activity charts are generated](./scripts/README.md)
