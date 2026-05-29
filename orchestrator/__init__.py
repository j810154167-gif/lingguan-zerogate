"""LingGuan-ZeroGate 多智能体编排运行时（Phase A / A0 骨架）。

本包只补"端到端能跑通"这一件事：把仓库已有的 6 个角色、schema、事件流、
边界、模型路由接成一个可运行、可审计、可回放的轻量编排骨架。

红线（全程强制）：META_MODE / trade_lock_usable=false / no_live_data /
不自动下单 / 不绕过 human_igniter / 不读密钥 / 不调外部 API。
"""

META_MODE = "META_MODE"
LIVE_DATA_STATUS = "no_live_data"
TRADE_LOCK_USABLE = False

__all__ = ["META_MODE", "LIVE_DATA_STATUS", "TRADE_LOCK_USABLE"]
