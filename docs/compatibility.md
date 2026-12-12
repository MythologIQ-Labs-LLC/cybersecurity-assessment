# Host compatibility

Static packaging results for the eight pinned v1.0.0 packages. No native behavior or effectiveness is established. Package readiness is not evidence of investigative completeness, reliable AI conclusions or comprehensive cybersecurity coverage. Use host-specific installation instructions and require separate authorization; this repository does not install anything.

| Host profile | All eight packages | Behavior |
| --- | --- | --- |
| `github-copilot` | PACKAGE_READY | NOT_TESTED |
| `claude-code` | PACKAGE_READY | NOT_TESTED |
| `openai-codex` | PACKAGE_READY | NOT_TESTED |
| `gemini-cli` | PACKAGE_READY | NOT_TESTED |
| `hermes-agent` | PACKAGE_READY | NOT_TESTED |
| `claude-apps` | PACKAGE_READY | NOT_TESTED |
| `gemini-apps` | PACKAGE_READY | NOT_TESTED |
| `m365-copilot-chat` | PACKAGE_READY | NOT_TESTED |
| `m365-agent-builder` | PACKAGE_READY | NOT_TESTED |
| `m365-agents-toolkit` | PACKAGE_READY | NOT_TESTED |
| `chatgpt` | HOLD | NOT_TESTED |
| `openclaude-other` | HOLD | NOT_TESTED |

## Download variants

Use the canonical ZIP where the manifest names it. Gemini and Microsoft adapter ZIPs are listed per skill and host in [distribution.json](../distribution.json); resolve their asset names relative to the [pinned release](https://github.com/Knapp-Kevin/skillz/releases/tag/authored-38a37861b6c07434d69431b831023cd03216eadb). Holds have no downloadable adapter. Do not infer support for an unassessed host.

All eight source packages are standalone; no common runtime or mandatory execution sequence is asserted.
