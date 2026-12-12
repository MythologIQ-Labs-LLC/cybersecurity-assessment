# Distribution and verification

Skillz is canonical. This repository is a downstream discovery and source distribution surface, not an independent release authority. The initial snapshot binds all eight v1.0.0 packages to upstream commit [38a37861](https://github.com/Knapp-Kevin/skillz/commit/38a37861b6c07434d69431b831023cd03216eadb) and the [published authored release](https://github.com/Knapp-Kevin/skillz/releases/tag/authored-38a37861b6c07434d69431b831023cd03216eadb). The [upstream manifest](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/authored-download-manifest.json) is the authority for canonical and host-specific archive digests. Its SHA-256 is `009d8d5d06b9435642ac77edb40d7a8d9b096658643f989312d7af1d35611984`.

The [distribution manifest](../distribution.json) is a selected projection of that source, not a new registry or release. Each `skills/<slug>` tree must match the upstream tree identity exactly. Run `python3 scripts/verify-distribution.py` in a Git checkout to compare committed tree and entrypoint identities and working-tree files against the pinned inventory. This checks integrity, not native behavior. To verify a downloaded ZIP, calculate its SHA-256 with a trusted local checksum utility and compare with the corresponding manifest record. Do not install an unverified archive.

## Updating the snapshot

1. Select a new published, qualified Skillz source commit and verify its manifest digest and package identities against its upstream receipts.
2. Import the complete canonical packages without changing any member, original license, mode or path within a package; do not mirror unrelated skills.
3. Reconcile distribution manifest, pinned download links, host table and scope notes. Run integrity checks and review the exact candidate before merging. Do not create an independent version of the same skill or claim upstream qualification for modified content.
4. Keep previous Git history and upstream pinned URLs available. Route semantic fixes to Skillz. A future distribution snapshot may advance independently of the website presentation only if its source is bound.

No automated synchronization, downstream ZIP release, new evaluator or credential is required. Source and artifacts remain independently inspectable.
