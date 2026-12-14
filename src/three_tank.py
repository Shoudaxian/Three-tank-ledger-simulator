"""Mass-balance based three-tank simulator. Standard library only."""
from __future__ import annotations
from dataclasses import dataclass, asdict
from math import copysign, sqrt, isfinite
from typing import Any

G = 9.81


@dataclass
class Parameters:
    tank_area: float = 0.02
    max_height: float = 1.2
    discharge_coefficient: float = 0.62
    connection_area_12: float = 1.0e-4
    connection_area_23: float = 1.0e-4
    outlet_area_1: float = 5.0e-5
    outlet_area_2: float = 5.0e-5
    outlet_area_3: float = 5.0e-5
    pump_flow_1: float = 2.0e-4
    pump_flow_3: float = 1.0e-4
    initial_levels: tuple[float, float, float] = (0.55, 0.35, 0.20)
    dt: float = 0.1
    duration: float = 600.0

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "Parameters":
        if data is None:
            return cls()
        allowed = set(cls.__dataclass_fields__)
        unknown = set(data) - allowed
        if unknown:
            raise ValueError(f"Unknown parameter(s): {', '.join(sorted(unknown))}")
        values = dict(data)
        if "initial_levels" in values:
            values["initial_levels"] = tuple(values["initial_levels"])
        p = cls(**values)
        p.validate()
        return p

    def validate(self) -> None:
        positive = ("tank_area", "max_height", "dt", "duration")
        nonnegative = (
            "discharge_coefficient", "connection_area_12", "connection_area_23",
            "outlet_area_1", "outlet_area_2", "outlet_area_3", "pump_flow_1", "pump_flow_3"
        )
        for key in positive:
            v = getattr(self, key)
            if not isinstance(v, (int, float)) or not isfinite(v) or v <= 0:
                raise ValueError(f"{key} must be a finite positive number")
        for key in nonnegative:
            v = getattr(self, key)
            if not isinstance(v, (int, float)) or not isfinite(v) or v < 0:
                raise ValueError(f"{key} must be a finite non-negative number")
        if len(self.initial_levels) != 3:
            raise ValueError("initial_levels must contain exactly three values")
        for h in self.initial_levels:
            if not isinstance(h, (int, float)) or not isfinite(h) or not 0 <= h <= self.max_height:
                raise ValueError("initial levels must be finite and within tank bounds")
        if self.duration / self.dt > 1_000_000:
            raise ValueError("simulation is limited to 1,000,000 steps")


def signed_orifice_flow(h_from: float, h_to: float, area: float, cd: float) -> float:
    delta = h_from - h_to
    if delta == 0 or area == 0 or cd == 0:
        return 0.0
    return copysign(cd * area * sqrt(2 * G * abs(delta)), delta)


def outlet_flow(height: float, area: float, cd: float) -> float:
    return cd * area * sqrt(2 * G * max(0.0, height))


def simulate(parameters: Parameters | dict[str, Any] | None = None) -> dict[str, Any]:
    p = parameters if isinstance(parameters, Parameters) else Parameters.from_dict(parameters)
    p.validate()
    dt = p.dt
    steps = int(round(p.duration / dt))
    levels = list(map(float, p.initial_levels))
    initial_volume = sum(levels) * p.tank_area
    pump_total = outlet_total = overflow_total = 0.0
    history = [{"time": 0.0, "h1": levels[0], "h2": levels[1], "h3": levels[2]}]
    max_step_residual = 0.0
    last_flows: dict[str, float] = {}

    for step in range(steps):
        old = levels[:]
        pump = [p.pump_flow_1, 0.0, p.pump_flow_3]
        q12 = signed_orifice_flow(old[0], old[1], p.connection_area_12, p.discharge_coefficient)
        q23 = signed_orifice_flow(old[1], old[2], p.connection_area_23, p.discharge_coefficient)
        edges = [(0, 1, max(0.0, q12)), (1, 0, max(0.0, -q12)),
                 (1, 2, max(0.0, q23)), (2, 1, max(0.0, -q23))]
        requested_out = [
            outlet_flow(old[i], [p.outlet_area_1, p.outlet_area_2, p.outlet_area_3][i],
                        p.discharge_coefficient) for i in range(3)
        ]
        incoming = pump[:]
        outgoing = [0.0, 0.0, 0.0]
        outlet_actual = [0.0, 0.0, 0.0]
        edge_actual = [0.0] * len(edges)
        order = sorted(range(3), key=lambda node: old[node], reverse=True)
        for src in order:
            edge_ids = [j for j, (a, _b, _v) in enumerate(edges) if a == src and _v > 0]
            requested = requested_out[src] + sum(edges[j][2] for j in edge_ids)
            available_rate = old[src] * p.tank_area / dt + incoming[src]
            scale = min(1.0, available_rate / requested) if requested > 0 else 1.0
            outlet_actual[src] = requested_out[src] * scale
            outgoing[src] = outlet_actual[src]
            for j in edge_ids:
                actual = edges[j][2] * scale
                edge_actual[j] = actual
                outgoing[src] += actual
                incoming[edges[j][1]] += actual
        new_levels = []
        overflow_rate = 0.0
        for i in range(3):
            volume = old[i] * p.tank_area + (incoming[i] - outgoing[i]) * dt
            if volume < 0 and volume > -1e-12:
                volume = 0.0
            if volume < -1e-10:
                raise ArithmeticError("negative tank volume after flow limiting")
            cap = p.max_height * p.tank_area
            if volume > cap:
                overflow_rate += (volume - cap) / dt
                volume = cap
            new_levels.append(volume / p.tank_area)
        levels = new_levels
        pump_step = sum(pump) * dt
        outlet_step = sum(outlet_actual) * dt
        overflow_step = overflow_rate * dt
        old_total = sum(old) * p.tank_area
        new_total = sum(levels) * p.tank_area
        residual = new_total - old_total - pump_step + outlet_step + overflow_step
        max_step_residual = max(max_step_residual, abs(residual))
        pump_total += pump_step
        outlet_total += outlet_step
        overflow_total += overflow_step
        if (step + 1) % max(1, int(round(1.0 / dt))) == 0 or step == steps - 1:
            history.append({"time": round((step + 1) * dt, 6), "h1": levels[0],
                            "h2": levels[1], "h3": levels[2]})
        last_flows = {
            "pump_1": pump[0], "pump_3": pump[2],
            "connection_12": edge_actual[0] - edge_actual[1],
            "connection_23": edge_actual[2] - edge_actual[3],
            "outlet_1": outlet_actual[0], "outlet_2": outlet_actual[1],
            "outlet_3": outlet_actual[2]
        }

    final_volume = sum(levels) * p.tank_area
    residual = final_volume - initial_volume - pump_total + outlet_total + overflow_total
    return {
        "parameters": {**asdict(p), "initial_levels": list(p.initial_levels)},
        "history": history,
        "summary": {
            "steps": steps, "initial_volume_l": initial_volume * 1000,
            "final_volume_l": final_volume * 1000, "pump_in_l": pump_total * 1000,
            "outlet_out_l": outlet_total * 1000, "overflow_l": overflow_total * 1000,
            "mass_balance_residual_m3": residual, "max_step_residual_m3": max_step_residual
        },
        "final_levels": levels,
        "final_flows_m3_s": last_flows
    }
