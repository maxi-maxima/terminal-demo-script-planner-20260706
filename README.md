# terminal-demo-script-planner-20260706

Generate a safe, reviewable terminal demo script from CLI examples so maintainers can record consistent videos, GIFs, or asciinema sessions.

## Pain point
AI coding agents, MCP registries, prompt packs, dependency updates, and demo assets now change faster than teams can review them. This tool gives maintainers a tiny local check that produces an actionable report before changes ship.

## Why now
Current developer trends show terminal AI agents, MCP servers, agent skills, cost/safety reviews, and multimedia developer content moving into daily workflows. Small automated guardrails are easier to adopt than another platform.

## Install
Requires Python 3.9+. No third-party dependencies.

```bash
python terminal_demo_script_planner.py --help
```

## Run
```bash
python terminal_demo_script_planner.py examples/sample_input.txt
```

For tools that compare folders, use the two sample folders under `examples/`.

## Example output
```text
See examples/expected_output.txt
```

## Self check
```bash
python tests/test_self.py
```

## Roadmap
- Add SARIF and GitHub Actions output.
- Add more domain-specific rules from community examples.
- Provide optional network checks while keeping offline mode as the default.
- Package as a pipx-friendly CLI.

## License
MIT
