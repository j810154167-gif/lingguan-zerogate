"""6 个 agent 角色的可运行 stub（A0：接口 + 占位逻辑，不放真实智力）。"""

from .base import Agent
from .human_igniter import HumanIgniter
from .datatidescout import DataTideScout
from .game_theory_reviewer import GameTheoryReviewer
from .main_agent import MainAgent
from .external_memory_substrate import ExternalMemorySubstrate
from .trae_solo_script_governor import TraeSoloScriptGovernor

__all__ = [
    "Agent",
    "HumanIgniter",
    "DataTideScout",
    "GameTheoryReviewer",
    "MainAgent",
    "ExternalMemorySubstrate",
    "TraeSoloScriptGovernor",
]
