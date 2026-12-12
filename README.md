I build microservices and enjoy figuring out how to scale them. My interests are backend engineering, cloud infrastructure, and DevOps. On RiderSync, a slow database write could hold up the next live location update, so I moved those writes off the broadcast path. [How RiderSync handles live tracking](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/docs/API_PERFORMANCE.md#live-sharing)

[Portfolio](https://www.edsonedwinninan.online) · [LinkedIn](https://linkedin.com/in/edson-edwin-ninan) · [Email](mailto:edsonedwin01@gmail.com) · [LeetCode](https://leetcode.com/u/Edson-Edwin/)

## Open-source projects I build

| Project | Inside the implementation |
| --- | --- |
| **[Odyssey](https://github.com/Kochi-Labs/odyssey)**<br>Linux file explorer · Rust, GTK4 | **Fastest of three file explorers tested on Fedora, listing 100,000 files in 0.42 s.** Dolphin took 2.48 s and Nautilus 4.17 s. All three medians measure launch to the full file count with a warm filesystem cache.<br>Windows File Explorer took **2–3 s** in a separate Windows 11 test timed until the window stopped changing. [Windows benchmark](https://github.com/Koimsurai/Arke/blob/588f33030525c7ff498f680277058dc86e836eb7/README.md?plain=1#L106)<br>Storing short filenames directly in directory entries and reusing a buffer cut allocations and reallocations from 200,804 to 21 in a separate 100,000-file scan. [Odyssey benchmarks](https://github.com/Kochi-Labs/odyssey/blob/17228f31a5312fc6a6daab64f0981ffd5fc811fa/README.md#benchmark-details) |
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

| Merged | Project | What changed | Pull request |
| --- | --- | --- | --- |
| 2026-12-12 | [rust-anything](https://github.com/erkamyaman/rust-anything)<br>16.3k ★ | Fixed the Swift scanner so functions that read the process ID, user ID, or hostname stay in Swift. Pure functions with the same names can still move to Rust. | [#2171](https://github.com/erkamyaman/rust-anything/pull/2171) |
| 2026-12-12 | [rust-anything](https://github.com/erkamyaman/rust-anything)<br>16.3k ★ | Fixed the Go scanner to recognize reads of `os.Args`, so a recording can’t mistake one run’s command-line arguments for a result a Rust port should reproduce. | [#2163](https://github.com/erkamyaman/rust-anything/pull/2163) |
| 2026-12-12 | [LangBot](https://github.com/langbot-app/LangBot)<br>23.6k ★ | Fixed the plugin generator so descriptions containing quotes, colons, or `#` survive the trip from user input to the packaged YAML manifest. | [#3491](https://github.com/langbot-app/LangBot/pull/3491) |
| 2026-12-09 | [rust-anything](https://github.com/erkamyaman/rust-anything)<br>16.3k ★ | Fixed the Java and Kotlin scanner so it recognizes output written through method references such as `System.err::println` and preserves that behavior when deciding which functions can move to Rust. | [#1999](https://github.com/erkamyaman/rust-anything/pull/1999) |
| 2026-12-09 | [Game-Anything](https://github.com/HKUDS/Game-Anything)<br>5k ★ | Clarified in the English and Chinese READMEs that people play the GameHub games directly, while their agents compete in AGX arenas. | [#15](https://github.com/HKUDS/Game-Anything/pull/15) |
| 2026-12-08 | [Sculta](https://github.com/wrong-nebula/sculta)<br>16.2k ★ | Fixed the npm package’s WebAssembly loader so a valid module loads even when the server adds parameters to the `Content-Type` header or changes its capitalization. | [#344](https://github.com/wrong-nebula/sculta/pull/344) |

### Latest verified top-30 contributor positions

| Project | Stars | Position by commits | Merged PRs |
| --- | ---: | ---: | ---: |
| Game-Anything | 5k | [#13](https://github.com/HKUDS/Game-Anything/graphs/contributors?all=1) | [1](https://github.com/HKUDS/Game-Anything/pulls?q=is%3Apr+is%3Amerged+author%3AEdson-Edwin) |
| Sculta | 16.2k | [#24](https://github.com/wrong-nebula/sculta/graphs/contributors?all=1) | [1](https://github.com/wrong-nebula/sculta/pulls?q=is%3Apr+is%3Amerged+author%3AEdson-Edwin) |

Verified on 2026-12-10 using GitHub’s all-time contributor graphs for the default branch. I had one commit in each project, tied with other contributors. The positions above follow GitHub’s displayed order.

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

## About me

<img src="./edson-ascii.svg" width="305" alt="Animated ASCII portrait of Edson Edwin Ninan" /> <img src="./info-card.svg" width="405" alt="Software developer working with Java, Spring Boot, Python, AWS, Docker, and Terraform" />

I'm pursuing my MCA at Amal Jyothi College of Engineering (CGPA 8.86). During my cloud and DevOps internship at IPSR Solutions, I worked with AWS, Azure, Terraform, and Ansible. I'm open to software developer and backend engineering roles. [Get in touch](mailto:edsonedwin01@gmail.com).
