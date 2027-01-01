# aeon-skills

Official [Agent Skills](https://agentskills.io/) for using [aeon](https://www.aeon-toolkit.org/en/stable/), the Python toolkit for time series machine learning.

These skills are written for **users of aeon** (researchers, data scientists and developers writing time series pipelines in Python) rather than contributors modifying the aeon library internals.

## Available skills

| Skill | Path | Coverage |
| --- | --- | --- |
| `aeon` | `skills/aeon/SKILL.md` | Estimator selection, array shapes, dataset loaders, classification, extrinsic regression, clustering, forecasting, anomaly detection, segmentation, similarity search and migration from sktime (verified on aeon 1.7.0). |

## Installation

### Cross-agent CLI (`skills.sh`)

Works with Claude Code, Codex, Antigravity, Cursor, GitHub Copilot and other compatible agents:

```bash
npx skills add aeon-toolkit/aeon-skills
```

To install a specific skill:

```bash
npx skills add aeon-toolkit/aeon-skills --skill aeon
```

### Claude Code marketplace

```text
/plugin marketplace add aeon-toolkit/aeon-skills
/plugin install aeon@aeon-skills
```

### Manual installation

Copy `skills/aeon/` into your agent's skills directory:

- Project-level (cross-agent): `.agents/skills/aeon/`
- Claude Code: `.claude/skills/aeon/` or `~/.claude/skills/aeon/`
- GitHub Copilot: `.github/skills/aeon/`

## Links

- Documentation: https://www.aeon-toolkit.org/en/stable/
- Source code: https://github.com/aeon-toolkit/aeon
- Datasets and benchmarks: https://www.timeseriesclassification.com/
- PyPI: https://pypi.org/project/aeon/

## Licence

BSD-3-Clause. See [LICENSE](LICENSE).
