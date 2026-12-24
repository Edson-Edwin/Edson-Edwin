# Edson Edwin Ninan

I’m looking for **backend engineering roles** focused on distributed systems and cloud infrastructure.<br>
I build real-time services and Linux tools in Java, Go, Rust and Python.<br>
MCA at Amal Jyothi College of Engineering · **Graduation expected in March 2027** · CGPA 8.86

[Portfolio](https://www.edsonedwinninan.online) · [LinkedIn](https://linkedin.com/in/edson-edwin-ninan) · [Email](mailto:edsonedwin01@gmail.com) · [LeetCode](https://leetcode.com/u/Edson-Edwin/)

## Engineering decisions

**[RiderSync · Keep live updates independent of database writes](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/docs/API_PERFORMANCE.md#live-sharing)**<br>
A slow database write used to delay the next GPS update. I separated WebSocket broadcasts from storage. While one write runs, each session keeps only the newest pending position.

**[Odyssey · Store matching files as ranges](https://github.com/Kochi-Labs/odyssey/pull/259)**<br>
In a million-file test, 999,996 matches formed four ranges. Storing those ranges cut the row index from at least 3.81 MiB to **96 bytes** on x86-64. Beyond 32 ranges, I use a flat index for direct lookups.

## Selected open-source contributions

| Project | What changed | Merged PRs |
| --- | --- | --- |
| [rust-anything](https://github.com/erkamyaman/rust-anything) | Fixed duplicate Python entry points when linking PyO3 libraries in a Cargo workspace. | [#2226](https://github.com/erkamyaman/rust-anything/pull/2226) |
| [Toolforge Toolkit](https://github.com/angrezichatterbox/toolforge_toolkit) | Packaged Deployr for pip and npm. Limited releases to the protected `prod` branch. | [#11](https://github.com/angrezichatterbox/toolforge_toolkit/pull/11), [#12](https://github.com/angrezichatterbox/toolforge_toolkit/pull/12) |
| [Sculta](https://github.com/wrong-nebula/sculta) | Fixed WebAssembly loading for mixed-case `Content-Type` headers and extra parameters. | [#344](https://github.com/wrong-nebula/sculta/commit/6c08f11ddb2a316e6af8328214a6b6e735a348ca) |
| [LangBot](https://github.com/langbot-app/LangBot) | Preserved quotes, colons and `#` in generated YAML plugin descriptions. | [#3491](https://github.com/langbot-app/LangBot/pull/3491) |
| [Archify](https://github.com/tt-a1i/archify) | Kept edited database fields and their change markers visible in Excalidraw exports. | [#1809](https://github.com/tt-a1i/archify/pull/1809) |
| [Muse4AI](https://github.com/andrew-babo/muse4ai) | Fixed glossary links for overlapping terms such as “API key” and “API”. | [#21](https://github.com/andrew-babo/muse4ai/pull/21) · [Release](https://github.com/andrew-babo/muse4ai/releases/tag/v2.1.1-beta.4) |

<details>
<summary><strong>rust-anything · PyO3 fix and seven more merged PRs</strong></summary>

Two generated libraries exported the same Python initializer. I gated it behind a Cargo feature enabled only for extension builds. The workspace linked successfully, and both extensions matched Python’s behavior in all 211 test cases.

- **Language bridges** — Handled Java functional operators ([#2250](https://github.com/erkamyaman/rust-anything/pull/2250)), explained why anonymous structs stay in Go ([#2253](https://github.com/erkamyaman/rust-anything/pull/2253)) and mapped Python’s `typing.Text` to Rust strings ([#2256](https://github.com/erkamyaman/rust-anything/pull/2256)).
- **Side effects** — Detected Java and Kotlin print references ([#1999](https://github.com/erkamyaman/rust-anything/pull/1999)), Go reads of `os.Args` ([#2163](https://github.com/erkamyaman/rust-anything/pull/2163)) and Swift process and host reads ([#2171](https://github.com/erkamyaman/rust-anything/pull/2171)).
- **CLI** — Named the crate in the suggested recording command ([#2265](https://github.com/erkamyaman/rust-anything/pull/2265)).

</details>

<details>
<summary><strong>Documentation contributions</strong></summary>

- [OpenClaw](https://github.com/openclaw/openclaw) [#215591](https://github.com/openclaw/openclaw/pull/215591) — Replaced two deleted scripts in the contributor checklist with the current import checks.
- [Obscura](https://github.com/h4ckf0r0day/obscura) [#1895](https://github.com/h4ckf0r0day/obscura/pull/1895) — Documented how to run all 33 benchmark stages with the same fixtures as CI.
- [Game-Anything](https://github.com/HKUDS/Game-Anything) [#15](https://github.com/HKUDS/Game-Anything/pull/15) — Clarified which games people and agents play in the English and Chinese READMEs.

</details>

[Explore my merged pull requests](https://github.com/search?q=is:pr+is:merged+author:Edson-Edwin&type=pullrequests)

## Featured projects

**[RiderSync](https://github.com/Edson-Edwin/RiderSync)** · Java, Spring Boot, Kafka, Redis, WebSockets<br>
A self-hosted platform for motorcycle clubs. Kafka carries ride events, Redis stores current state and WebSockets stream live locations to riders. [Gateway](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/gateway/nginx.conf) · [Self-hosting guide](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/docs/HOSTING_STEP_BY_STEP.md)

**[Odyssey](https://github.com/Kochi-Labs/odyssey)** · Rust, GTK4<br>
In this Linux file manager, I halved startup row bindings for a 100,000-file folder and cut [median row setup CPU time](https://github.com/Kochi-Labs/odyssey/blob/ad3a19889552abd3b2c3ad79eb26261c14cb74f2/README.md#benchmark-details) from 5.18 ms to 2.95 ms.

**[Terraform Provider for Zoho Catalyst](https://github.com/Edson-Edwin/terraform-provider-catalyst)** · Go, Terraform<br>
Manages AppSail services, NoSQL items and storage objects. In a live test, a second plan showed no changes and teardown removed all three resources. [Test result](https://github.com/Edson-Edwin/terraform-provider-catalyst/blob/e428e2dbf77584bf508bfdb0be6f11f70d009338/API_COVERAGE.md?plain=1#L608) · [Quickstart](https://github.com/Edson-Edwin/terraform-provider-catalyst/blob/HEAD/examples/quickstart/README.md)

<details>
<summary><strong>More projects and contributions</strong></summary>

- **[Compass](https://github.com/Wikimedians-of-Kerala-UG-Technical/Compass)** — [Added paginated references and async HTTP requests](https://github.com/Wikimedians-of-Kerala-UG-Technical/Compass-Fork/pull/4) so Wikipedia editors can load more sources without reloading the article guide.
- **[DriftShare](https://github.com/Edson-Edwin/Driftshare)** — Streams files up to 5 GB between browsers over WebRTC, with independent retries for each recipient.
- **[FaceLock](https://github.com/Edson-Edwin/linux-face-unlock)** — Overlaps camera startup with model loading for Linux face unlock. [Benchmark data](https://github.com/Edson-Edwin/linux-face-unlock/blob/HEAD/benchmarks/model-cache.json)
- **[Hyprland dotfiles](https://github.com/Edson-Edwin/dots-hyprland)** — Built a Fedora system monitor that stops sampling when its panel closes. [Edson edition guide](https://github.com/Edson-Edwin/dots-hyprland/blob/HEAD/EDSON.md)
- **[Sheets Mailer](https://github.com/Edson-Edwin/Sheets_Mailer)** — Previews personalized emails from a spreadsheet and checks sending quotas before delivery.
- **[Mandhi Calc](https://github.com/Edson-Edwin/mandhi-calc)** — Splits restaurant bills by portions and shared extras, including taxes and adjustments.

More Odyssey work includes [duplicate file detection](https://github.com/Kochi-Labs/odyssey/pull/108), [retries for failed copies](https://github.com/Kochi-Labs/odyssey/pull/110) and [per-file progress for network transfers](https://github.com/Kochi-Labs/odyssey/pull/157).

</details>

[Browse my repositories](https://github.com/Edson-Edwin?tab=repositories)

## Technical articles

- [Inside RiderSync: APIs, events, and live ride state](https://www.edsonedwinninan.online/writing/34d95b1f-2dcb-4528-a37d-c88f06e89409)
- [From code to a self-hosted Linux service](https://www.edsonedwinninan.online/writing/d0cfe4e0-0843-42b4-851a-c528cf856499)
- [Open-source contributions, December 2026](https://www.edsonedwinninan.online/writing/open-source-contributions-december-2026)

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
