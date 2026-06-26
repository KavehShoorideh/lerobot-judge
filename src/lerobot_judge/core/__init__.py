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

"""lerobot_judge.core -- prediction-powered audited comparison engine.

Implements PPI++ with cost-aware auditing and an anytime-valid betting
e-process. numpy/scipy only; no torch, transformers, or lerobot.
"""

from .eprocess import BettingEProcess, Obs
from .payoff import Comparison
from .auditing import MaxEvidenceAuditor, UniformAuditor, NeymanAuditor, Auditor
from .compare import compare, make_world, CheapVLM, GoldSource, Result

__all__ = [
    "BettingEProcess",
    "Obs",
    "Comparison",
    "MaxEvidenceAuditor",
    "UniformAuditor",
    "NeymanAuditor",
    "Auditor",
    "compare",
    "make_world",
    "CheapVLM",
    "GoldSource",
    "Result",
]
