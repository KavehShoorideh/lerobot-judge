# lerobot-judge

Success-signal evaluation infrastructure for robot policies. Produces 0/1 success labels from raw episode data, suitable for passing to `lerobot-compare` for hypothesis testing.

## What lives here

| Module | Purpose |
|---|---|
| `evaluators/base.py` | `Rollout`, `Evaluator` protocol, `HumanGold` |
| `evaluators/stub.py` | `StubVLM` — synthetic evaluator for testing |
| `evaluators/vlm.py` | `VLMJudge`, `RubricVLM` — Qwen2.5-VL judge |
| `evaluators/internal.py` | `AutomaticChecker`, `InternalState` — cheap heuristic judges |
| `evaluators/calibrate.py` | `Recalibrate`, `CalibratedEvaluator` — isotonic calibration |
| `core/auditing.py` | `MaxEvidenceAuditor`, `UniformAuditor`, `NeymanAuditor` |
| `core/payoff.py` | `Comparison` — prediction-powered inference (PPI++) |
| `core/compare.py` | `compare()` — audited comparison engine using all of the above |
| `core/eprocess.py` | `BettingEProcess` — anytime-valid betting e-process |

## Usage

```python
from lerobot_judge.evaluators import RubricVLM
from lerobot_judge.core import compare, make_world

# Score episodes with a VLM judge, then run audited comparison
```

## Dependencies

- `numpy`, `scipy` — core (always required)
- `torch`, `transformers`, `pillow`, `qwen-vl-utils` — VLM inference (optional, install with `pip install lerobot-judge[vlm]`)

## Notes on the audited comparison path

`core/compare.py` (`compare()`) implements prediction-powered inference (PPI++) with cost-aware auditing. A cheap judge runs on every rollout and human labels are spent only where they move the decision. See `core/auditing.py` and `core/payoff.py`.

This lives here (not in `lerobot-compare`) because it tightly couples the scoring infrastructure (cheap judge quality, audit cost) with the statistical engine. The simpler `compare_success()` in `lerobot-compare` is the right interface when labels are pre-computed.
