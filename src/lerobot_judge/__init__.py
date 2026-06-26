#!/usr/bin/env python

# Copyright 2026 Kaveh Shoorideh
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""lerobot-judge: success-signal evaluation infrastructure for robot policies.

Takes raw episode data and produces 0/1 success labels suitable for passing
to lerobot-compare for hypothesis testing.  VLM scoring, human labelling,
calibration, and prediction-powered audited comparison all live here.
"""
__version__ = "0.1.0"

from .evaluators import (
    Evaluator,
    HumanGold,
    Rollout,
    StubVLM,
    AutomaticChecker,
    InternalState,
    Recalibrate,
    CalibratedEvaluator,
    LabelRecord,
    EvaluatorUpdater,
)

__all__ = [
    "Rollout",
    "Evaluator",
    "HumanGold",
    "StubVLM",
    "AutomaticChecker",
    "InternalState",
    "Recalibrate",
    "CalibratedEvaluator",
    "LabelRecord",
    "EvaluatorUpdater",
]
