# Edson Edwin Ninan

I build backend services and cloud infrastructure. I'm pursuing postgraduation in Computer Application at Amal Jyothi College of Engineering (CGPA 8.86) and looking for a backend engineering role.

[Portfolio](https://www.edsonedwinninan.online) · [LinkedIn](https://linkedin.com/in/edson-edwin-ninan) · [Email](mailto:edsonedwin01@gmail.com) · [LeetCode](https://leetcode.com/u/Edson-Edwin/)

## Selected projects

- **RiderSync** helps motorcycle clubs plan group rides and share live locations. A slow database write used to delay the next location update. I moved snapshot writes into a separate queue that keeps only the newest pending point, so riders can keep broadcasting. [Live tracking design](https://github.com/Edson-Edwin/RiderSync/blob/HEAD/docs/API_PERFORMANCE.md#live-sharing)
- **Odyssey** is a Linux file explorer written in Rust. Storing short filenames directly in directory entries and reusing a buffer cut allocations and reallocations from 200,804 to 21 in a scan of 100,000 short filenames. [Benchmark and methodology](https://github.com/Kochi-Labs/odyssey/blob/17228f31a5312fc6a6daab64f0981ffd5fc811fa/README.md#benchmark-details)
- **Terraform Provider for Zoho Catalyst** manages cloud resources in Go. I tested it by provisioning an AppSail service, a NoSQL item, and a private storage object. A second Terraform plan reported no changes, and teardown removed all three. [Integration test results](https://github.com/Edson-Edwin/terraform-provider-catalyst/blob/e428e2dbf77584bf508bfdb0be6f11f70d009338/API_COVERAGE.md?plain=1#L608)

## Open-source contributions

- **rust-anything** — I fixed the scanner so it recognizes Java and Kotlin output calls written as method references, and mapped Python’s `typing.Text` to Rust’s `String`. [Scanner fix](https://github.com/erkamyaman/rust-anything/pull/1999) · [More merged fixes](https://github.com/erkamyaman/rust-anything/pulls?q=is%3Apr+is%3Amerged+author%3AEdson-Edwin)
- **LangBot** — I fixed the plugin generator so descriptions with quotes or `#` survive packaging into a YAML manifest. [Generator fix](https://github.com/langbot-app/LangBot/pull/3491)
- **Sculta** — I fixed a WebAssembly loader that rejected valid responses when servers added parameters to the content type. [Loader fix](https://github.com/wrong-nebula/sculta/pull/344)
