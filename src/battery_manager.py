"""Battery-aware inference manager for low-cost rural school laptops.

Selects thread count (`OMP_NUM_THREADS`), max generated tokens, and power mode
based on AC/battery status. Optionally reads live OS battery state via `psutil`
when available, with graceful fallback to manual mode control.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Dict


@dataclass
class PowerProfile:
    """Inference settings tied to a laptop power state."""

    mode: str
    omp_num_threads: int
    max_tokens: int
    estimated_watts: float


class BatteryManager:
    """Controls CPU thread count and answer length for normal vs battery mode."""

    def __init__(
        self,
        total_cores: int | None = None,
        battery_wh: float = 42.0,
    ) -> None:
        self.total_cores = total_cores or max((os.cpu_count() or 4) // 2, 2)
        self.battery_wh = battery_wh
        self.current_mode = "normal"

    def detect_power_state(self) -> Dict[str, object]:
        """Query OS battery state via psutil when available, falling back cleanly."""
        try:
            import psutil  # type: ignore

            batt = psutil.sensors_battery()
            if batt is None:
                return {
                    "source": "manual",
                    "plugged_in": None,
                    "percent": None,
                    "recommended_mode": self.current_mode,
                }
            plugged = bool(batt.power_plugged)
            pct = round(float(batt.percent), 1)
            return {
                "source": "os-sensor",
                "plugged_in": plugged,
                "percent": pct,
                "recommended_mode": "normal" if plugged else "battery",
            }
        except Exception:
            return {
                "source": "manual",
                "plugged_in": None,
                "percent": None,
                "recommended_mode": self.current_mode,
            }

    def set_mode(self, mode: str) -> PowerProfile:
        """Switch between 'normal' (AC/full speed) and 'battery' (eco) modes."""
        normalized = mode.strip().lower()
        if normalized not in {"normal", "battery"}:
            raise ValueError(f"Unsupported power mode: {mode}")
        self.current_mode = normalized
        return self.get_profile()

    def get_profile(self) -> PowerProfile:
        """Return the active PowerProfile."""
        if self.current_mode == "battery":
            return PowerProfile(
                mode="battery",
                omp_num_threads=max(1, min(2, self.total_cores)),
                max_tokens=96,
                estimated_watts=10.5,
            )
        return PowerProfile(
            mode="normal",
            omp_num_threads=max(2, self.total_cores),
            max_tokens=192,
            estimated_watts=18.0,
        )

    def estimate_battery_minutes(self, mode: str | None = None) -> float:
        """Estimate runtime in minutes on a full charge for the given power mode."""
        target = self.current_mode if mode is None else mode.strip().lower()
        watts = 10.5 if target == "battery" else 18.0
        return round((self.battery_wh / watts) * 60.0, 1)

    def status(self) -> Dict[str, object]:
        """Return a JSON-serializable summary of the current power configuration."""
        profile = self.get_profile()
        sensor = self.detect_power_state()
        return {
            "mode": profile.mode,
            "omp_num_threads": profile.omp_num_threads,
            "max_tokens": profile.max_tokens,
            "estimated_watts": profile.estimated_watts,
            "estimated_battery_minutes_normal": self.estimate_battery_minutes("normal"),
            "estimated_battery_minutes_battery": self.estimate_battery_minutes("battery"),
            "battery_wh": self.battery_wh,
            "source": sensor["source"],
            "plugged_in": sensor["plugged_in"],
            "battery_percent": sensor["percent"],
            "recommended_mode": sensor["recommended_mode"],
        }
