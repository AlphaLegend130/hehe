from __future__ import annotations

import argparse
import math
import os
from pathlib import Path

import numpy as np
import pygame


WIDTH, HEIGHT = 1920, 1080
VIDEO_SCALE = 1.0
FPS = 30
VIDEO_FOLDER = "video"
INTRO_SECONDS = 4.0
LOOP_SECONDS = 11.0
BACKGROUND = (3, 5, 10)
SEED = 7

DAWN_SECONDS = 1.2
DAWN_SPREAD = 0.5
RISE_SECONDS = 0.8
RISE_DEPTH = 0.9
BLOOM_DELAY = 0.35
BLOOM_SECONDS = 1.2
RING_SECONDS = 2.4
RING_SPREAD, RING_WAVELENGTH, RING_FLAT = 2.2, 0.30, 0.32
RING_HEIGHT, RING_SIZES, RING_SHINE, RING_SHIFT = 0.45, (0.05, 0.15), 0.45, 0.012
FLARE = 0.40
BREATH = 0.10

HORIZON = 0.73
MOON_X, MOON_Y, MOON_R = 0.63, 0.31, 0.066
MARIA = 0.22
HALO_SIZE = 0.20
FAR_RIDGE = ((-1.5, 0.62), (0.0, 0.60), (0.20, 0.62), (0.40, 0.655), (0.52, 0.665), (0.62, 0.655), (0.80, 0.63), (1.0, 0.60), (2.5, 0.62))
NEAR_RIDGE = ((-1.5, 0.48), (0.0, 0.43), (0.08, 0.42), (0.22, 0.51), (0.36, 0.62), (0.48, 0.70), (0.56, 0.715), (0.64, 0.70),
              (0.78, 0.62), (0.90, 0.55), (1.0, 0.52), (2.5, 0.56))
CLOUD_COVER, CLOUD_SOFT, CLOUD_EDGE = 0.31, 0.16, 9.0
CLOUD_SCALE = (2, 6.5)
CLOUD_DRIFT = 0.5
MIST = 0.55
SHORE_HEIGHT = 0.016
HORIZON_WIDTH, HORIZON_GLOW = 0.008, 0.35

WATER_DEPTH = 0.05
REFLECTION = 0.45
GLITTER_REACH = 0.60
GLITTER_END = 0.46
PATH_SHEEN = 0.35
RIPPLE = 0.012

LOTUSES = (
    (0.45, 0.775, 0.060, 0.75, 0.50), (0.85, 0.800, 0.085, 0.85, 0.60), (0.28, 0.835, 0.095, 0.85, 0.75),
    (0.91, 0.975, 0.085, 0.90, 0.90), (0.12, 1.100, 0.090, 0.85, 1.05), (0.62, 1.225, 0.350, 1.00, 1.40),
    (0.17, 1.420, 0.120, 0.90, 1.25),
    (-0.22, 0.820, 0.075, 0.80, 0.55), (-0.48, 0.960, 0.095, 0.85, 0.70), (-0.35, 1.240, 0.130, 0.90, 0.95),
    (-0.12, 1.540, 0.150, 0.92, 1.15), (0.03, 0.790, 0.055, 0.72, 0.45), (0.36, 0.920, 0.080, 0.82, 0.68),
    (0.55, 0.860, 0.070, 0.78, 0.62), (0.72, 0.940, 0.090, 0.86, 0.78), (1.06, 0.840, 0.080, 0.82, 0.65),
    (1.24, 1.040, 0.115, 0.88, 0.88), (1.48, 1.290, 0.145, 0.92, 1.10), (1.05, 1.320, 0.155, 0.92, 1.18),
    (0.88, 1.520, 0.175, 0.95, 1.30), (0.42, 1.580, 0.180, 0.95, 1.35), (1.36, 1.600, 0.195, 0.96, 1.45),
)
PETAL_RINGS = ((8, 1.00, 4.0, 0.48), (7, 0.98, 22.0, 0.58), (6, 0.92, 42.0, 0.66),
               (5, 0.86, 60.0, 0.70), (4, 0.76, 74.0, 0.70))
PETAL_STEPS = (170, 60)
BLOOM_FRAMES = 250
PETAL_CURVE = 30.0
PETAL_CONTRAST = 0.14
SIMPLE_BELOW = 0.15
PETAL_CUP = 0.35
PETAL_ROOT = 0.10
CLOSED_ANGLE = 84.0
CORE_RADIUS, CORE_HEIGHT = 0.16, 0.10
CAMERA_TILT = (5.0, 17.0)
TILT_DEPTH = 0.45
AMBIENT = 0.35
SPILL = 0.55

FIREFLIES = 90
WATER_SPARKS = 320
STARS = 220

CHAR_SIZE = 11
LINE_HEIGHT = 0.95
BOLD = True
CELL_FILL = 0.30
BRIGHTNESS = 1.15
CHAR_GAIN = 1.25
GLOW_RADII = (2, 9)
GLOW_GAINS = (0.55, 0.45)

SKY_TOP, SKY_LOW = (5, 10, 20), (20, 34, 52)
MOON_LIGHT, MOON_HALO = (236, 240, 228), (60, 86, 112)
CLOUD_DARK, CLOUD_LIT = (30, 42, 58), (168, 186, 206)
FAR_HILL, NEAR_HILL, HILL_LIT, FOG_COLOR = (36, 50, 68), (9, 14, 22), (58, 74, 94), (76, 94, 112)
SHORE_COLOR, HORIZON_LINE = (5, 9, 15), (96, 118, 140)
WATER_FAR, WATER_NEAR, GLINT_COLOR = (40, 58, 74), (10, 26, 36), (230, 240, 255)
PETAL_INNER, PETAL_PINK, PETAL_TIP, PETAL_EDGE = (255, 214, 170), (240, 110, 132), (214, 70, 110), (255, 210, 216)
CORE_COLOR, FIREFLY_COLOR, STAR_COLOR = (255, 196, 110), (255, 140, 50), (200, 214, 240)
HALO_GLOW, MOON_GLOW, CLOUD_GLOW, GLINT_GLOW, PETAL_GLOW, FIREFLY_GLOW, SPARK_GLOW = 0.25, 0.9, 0.25, 0.5, 0.6, 6.0, 0.15

USERNAME = "diamondart.dev"
HUD_SIZE = 25
HUD_MARGIN = 56
HUD_COLOR = (190, 190, 190)
HUD_DIM = (130, 130, 130)
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"


SKY_M, MOON_M, CLOUD_M, HILL_M, WATER_M, GLINT_M, PETAL_M, CORE_M, FIREFLY_M, STAR_M = range(10)
RAMPS = (" .:", "-=+*#%@", " .,:;~=+*", " .,:;!|", " .-~=+", ".+*#", ".:-=+*#%@", "oO0@", ".o*@", ".+*")
LUMA = np.array([0.30, 0.59, 0.11], np.float32)
TAU = math.tau
GOLDEN = math.pi * (3.0 - math.sqrt(5.0))


def rgb(color) -> np.ndarray:
    return np.array(color, dtype=np.float32)


def smoothstep(lo, hi, x):
    x = np.clip((x - lo) / (hi - lo), 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x)


def mix(a, b, t):
    return a + (b - a) * np.asarray(t)[..., None]


def value_noise(x, y, seed: int, period: int = 0):
    xi, yi = np.floor(x), np.floor(y)
    fx, fy = smoothstep(0.0, 1.0, x - xi), smoothstep(0.0, 1.0, y - yi)

    def corner(i, j):
        column = np.mod(xi + i, period) if period else xi + i
        h = np.sin(column * 127.1 + (yi + j) * 311.7 + seed * 74.7) * 43758.5453
        return h - np.floor(h)

    top = corner(0, 0) + (corner(1, 0) - corner(0, 0)) * fx
    bottom = corner(0, 1) + (corner(1, 1) - corner(0, 1)) * fx
    return top + (bottom - top) * fy


def fbm(x, y, octaves: int, seed: int, period: int = 0):
    total, amp, norm = 0.0, 0.5, 0.0
    for k in range(octaves):
        total = total + amp * value_noise(x, y, seed + k, period)
        norm += amp
        x, y, amp = x * (2.0 if period else 2.03) + 1.7, y * 2.03 + 9.2, amp * 0.5
        period *= 2
    return total / norm


def ridge(x, points, roughness: float, seed: int):
    px, py = np.array(points).T
    return np.interp(x, px, py) + roughness * (fbm(x * 9.0, np.full_like(x, float(seed)), 4, seed) - 0.5)


def cloud_noise(x, y):
    return fbm(x * CLOUD_SCALE[0], y * CLOUD_SCALE[1], 5, 3, CLOUD_SCALE[0])


def night_sky(x, y, moon: bool = True):
    d = np.hypot(x - MOON_X, y - MOON_Y)
    color = mix(rgb(SKY_TOP), rgb(SKY_LOW), np.clip(y / HORIZON, 0, 1) ** 1.6)
    emit = np.zeros_like(color)
    kind = np.full(x.shape, SKY_M, np.int8)
    if moon:
        halo = np.exp(-d / HALO_SIZE)[..., None]
        color += rgb(MOON_HALO) * halo
        emit += rgb(MOON_HALO) * HALO_GLOW * halo
    far = y > ridge(x, FAR_RIDGE, 0.012, 2)
    color[far] = mix(rgb(FAR_HILL), rgb(FOG_COLOR), 0.6 * smoothstep(0.55, HORIZON, y))[far]
    kind[far] = HILL_M
    top = ridge(x, NEAR_RIDGE, 0.02, 5)
    near = y > top
    crest = smoothstep(top + 0.05, top, y) * fbm(x * 16, y * 34, 4, 8)
    color[near] = mix(rgb(NEAR_HILL), rgb(HILL_LIT), np.clip(1.3 * crest, 0, 1))[near]
    emit[near] = 0
    kind[near] = HILL_M
    mist = smoothstep(HORIZON - 0.11, HORIZON, y) * (0.5 + 0.5 * fbm(x * 5, y * 22, 3, 9))
    color = mix(color, rgb(FOG_COLOR), MIST * mist)
    shore = y > HORIZON - SHORE_HEIGHT * (0.5 + fbm(x * 40, np.full_like(x, 3.0), 3, 17))
    color[shore], emit[shore], kind[shore] = rgb(SHORE_COLOR), 0, HILL_M
    if moon:
        r = d / MOON_R
        disk = r < 1
        maria = smoothstep(0.50, 0.66, fbm((x - MOON_X) / MOON_R * 1.6, (y - MOON_Y) / MOON_R * 1.6, 4, 11))
        limb = np.sqrt(np.clip(1 - r * r, 0, 1))
        face = rgb(MOON_LIGHT) * ((0.70 + 0.30 * limb) * (1 - MARIA * maria))[..., None]
        color[disk], kind[disk] = face[disk], MOON_M
        emit += rgb(MOON_LIGHT) * (MOON_GLOW * smoothstep(1.08, 0.9, r))[..., None]
    cover = smoothstep(1.3 * MOON_R, 3.6 * MOON_R, d) * smoothstep(HORIZON - 0.03, HORIZON - 0.16, y) * ~near
    return color, emit, kind, cover


def petal_color(s, v):
    color = mix(rgb(PETAL_INNER), rgb(PETAL_PINK), smoothstep(0.05, 0.55, s))
    color = mix(color, rgb(PETAL_TIP), 0.8 * smoothstep(0.60, 1.0, s))
    return mix(color, rgb(PETAL_EDGE), 0.75 * smoothstep(0.2, 0.6, s) * smoothstep(0.78, 1.0, np.abs(v)))


def box_blur(light: np.ndarray, radius: int, axis: int) -> np.ndarray:
    light = np.moveaxis(light, axis, 0)
    edge = np.zeros((radius + 1,) + light.shape[1:], light.dtype)
    total = np.cumsum(np.concatenate([edge, light, edge[:radius]]), axis=0)
    return np.moveaxis((total[2 * radius + 1:] - total[:-2 * radius - 1]) / (2 * radius + 1), 0, axis)


def soft_glow(light: np.ndarray, radius: int) -> np.ndarray:
    for axis in (0, 1, 0, 1):
        light = box_blur(light, radius, axis)
    return light


class Lotus:
    def __init__(self, x: float, y: float, size: float, opening: float, start: float, rng):
        self.anchor, self.size, self.opening, self.start = (x, y), size, opening, start
        low, high = CAMERA_TILT
        self.tilt = math.radians(low + (high - low) * float(smoothstep(0.0, TILT_DEPTH, y - HORIZON)))
        petals = []
        rings = PETAL_RINGS if size >= SIMPLE_BELOW else PETAL_RINGS[::2]
        for ring, (count, length, angle, width) in enumerate(rings):
            turn = rng.uniform(0, TAU)
            for k in range(count):
                petals.append((ring * (len(PETAL_RINGS) - 1) / max(1, len(rings) - 1), (-1) ** k, turn + TAU * k / count + rng.uniform(-0.1, 0.1), length * rng.uniform(0.94, 1.04),
                               math.radians(angle + rng.uniform(-4, 4)), width * rng.uniform(0.92, 1.06)))
        self.ring, alternate, self.phi, self.length, self.angle, self.width = (np.array(c, np.float32)[:, None, None] for c in zip(*petals))
        steps = [max(8, round(n * size)) for n in PETAL_STEPS]
        s, v = np.meshgrid(np.linspace(0, 1, steps[0]), np.linspace(-1, 1, steps[1]), indexing="ij")
        self.s, self.v = s[None].astype(np.float32), v[None].astype(np.float32)
        tone = (rng.uniform(0.94, 1.04, (len(petals), 1, 1)) * (1 + PETAL_CONTRAST * alternate)).astype(np.float32)
        self.color = petal_color(self.s, self.v) * tone[..., None]
        k = np.arange(500)
        r = CORE_RADIUS * np.sqrt((k + 0.5) / len(k))
        self.core = np.stack([r * np.cos(k * GOLDEN), CORE_HEIGHT + 0.05 * (1 - (r / CORE_RADIUS) ** 2), r * np.sin(k * GOLDEN)], 1)

    def rise(self, seconds: float) -> float:
        return float(smoothstep(self.start, self.start + RISE_SECONDS, seconds))

    def bloom(self, seconds: float) -> float:
        begin = self.start + BLOOM_DELAY
        return float(smoothstep(begin, begin + BLOOM_SECONDS, seconds))

    def glow(self, seconds: float, phase: float) -> float:
        if seconds >= INTRO_SECONDS:
            return 1.0 + BREATH * math.sin(phase)
        begin = self.start + BLOOM_DELAY
        flare = math.sin(math.pi * float(np.clip((seconds - begin - BLOOM_SECONDS + 0.6) / 0.9, 0, 1))) ** 2
        return float(smoothstep(begin + 0.1, begin + 1.3, seconds)) + FLARE * flare * self.opening

    def points(self, progress: float, rise: float):
        lag = 0.5 * self.ring / (len(PETAL_RINGS) - 1)
        b = smoothstep(0.0, 1.0, progress * 1.5 - lag) * self.opening
        curve = math.radians(PETAL_CURVE)
        start = math.radians(CLOSED_ANGLE) + (self.angle - math.radians(CLOSED_ANGLE)) * b - curve / 2
        e = start + curve * self.s
        out = PETAL_ROOT + self.length * (np.sin(e) - np.sin(start)) / curve
        up = self.length * (np.cos(start) - np.cos(e)) / curve + 0.03 * self.ring
        half = 0.5 * self.width * self.length * np.maximum(np.sin(math.pi * self.s ** 0.75), 0) ** 0.8 * (0.7 + 0.3 * b)
        lift = PETAL_CUP * self.v ** 2 * half
        cos_p, sin_p = np.cos(self.phi), np.sin(self.phi)
        radial = out - lift * np.sin(e)
        pos = np.stack([radial * cos_p - self.v * half * sin_p, up + lift * np.cos(e),
                        radial * sin_p + self.v * half * cos_p], -1)
        tilt = self.tilt
        facing = np.cos(e) * math.sin(tilt) - np.sin(e) * sin_p * math.cos(tilt)
        light = (1 - self.s) ** 0.8 * np.where(facing > 0, 1.0, 0.55) + 0.35 * smoothstep(0.75, 1.0, np.abs(self.v))
        light = np.broadcast_to(light, self.color.shape[:3])
        kind = np.full(len(self.core) + light.size, PETAL_M, np.int8)
        kind[light.size:] = CORE_M
        pos = np.concatenate([pos.reshape(-1, 3), self.core]) - [0.0, (1.0 - rise) * RISE_DEPTH, 0.0]
        above = pos[:, 1] >= 0
        return (pos[above], np.concatenate([self.color.reshape(-1, 3), np.tile(rgb(CORE_COLOR), (len(self.core), 1))])[above],
                np.concatenate([light.ravel(), np.full(len(self.core), 1.6)])[above], kind[above])


class Scene:
    def __init__(self, width: int, height: int, cell_w: int, cell_h: int):
        self.cols, self.rows = width // cell_w, height // cell_h
        ref_w = height * (1080 / 1920)
        self.x_offset = (width - ref_w) / 2.0 / ref_w
        self.unit = (cell_w / ref_w, cell_h / ref_w)
        x, y = np.meshgrid(
            (np.arange(self.cols) + 0.5) * self.unit[0] - self.x_offset,
            (np.arange(self.rows) + 0.5) * self.unit[1],
        )
        self.x_min, self.x_max = float(x.min()), float(x.max())
        self.reach = np.hypot(x - MOON_X, y - MOON_Y)
        self.color, self.emit, self.kind, cover = night_sky(x, y)
        self.top = int(np.searchsorted(y[:, 0], HORIZON))
        self._build_clouds(x[:self.top], y[:self.top], cover[:self.top])
        wx, wy = x[self.top:], y[self.top:] - HORIZON
        distance = WATER_DEPTH / (wy + 0.006)
        across = (x[self.top:] - 0.5) * distance
        grain = fbm(wx * 7, wy * 18, 3, 13)
        self.waves = (distance * 6 + across * 1.1 + grain * 4, distance * 11 - across * 1.9,
                      distance * 27 + across * 4.5 + grain * 6, distance * 19 - across * 6)
        self.water = mix(rgb(WATER_FAR), rgb(WATER_NEAR), smoothstep(0, 0.6, wy))
        self.path = np.exp(-((wx - MOON_X) / (0.012 + 0.28 * wy)) ** 2) * smoothstep(0, 0.015, wy) * np.exp(-wy / GLITTER_REACH) * smoothstep(GLITTER_END, GLITTER_END - 0.18, wy)
        self.mirror = night_sky(wx, HORIZON - wy, moon=False)[0] * (REFLECTION * np.exp(-wy / 0.30))[..., None]
        self.ripple = RIPPLE * wy / self.unit[0]
        self.edge = np.exp(-(wy / HORIZON_WIDTH) ** 2) * (0.45 + 0.8 * fbm(wx * 14, np.full_like(wx, 5.0), 3, 21) + 0.6 * np.exp(-((wx - MOON_X) / 0.12) ** 2))
        self.wx, self.wy = wx, wy
        rng = np.random.default_rng(SEED)
        self.lotuses = [Lotus(*spec, rng) for spec in LOTUSES]
        self.main = max(range(len(self.lotuses)), key=lambda i: self.lotuses[i].size)
        self.spills = [SPILL * np.exp(-((wx - f.anchor[0]) / (2.4 * f.size)) ** 2 - ((wy + HORIZON - f.anchor[1]) / (0.5 * f.size)) ** 2)
                       for f in self.lotuses]
        self.flies = np.stack([rng.uniform(self.x_min, self.x_max, FIREFLIES), rng.uniform(0.80, 1.74, FIREFLIES),
                               rng.uniform(0.01, 0.04, FIREFLIES), rng.integers(1, 3, FIREFLIES), rng.integers(1, 3, FIREFLIES),
                               rng.uniform(0, TAU, FIREFLIES), rng.uniform(0, TAU, FIREFLIES), rng.integers(1, 4, FIREFLIES),
                               rng.uniform(1.8, 3.2, FIREFLIES)], 1)
        self.sparks = np.stack([rng.uniform(self.x_min, self.x_max, WATER_SPARKS), HORIZON + 0.02 + rng.uniform(0, 1, WATER_SPARKS) ** 1.6 * 1.0,
                                rng.integers(1, 5, WATER_SPARKS), rng.uniform(0, TAU, WATER_SPARKS)], 1)
        self.stars = np.stack([rng.uniform(self.x_min, self.x_max, STARS), rng.uniform(0.01, 0.60, STARS),
                               rng.integers(1, 4, STARS), rng.uniform(0, TAU, STARS)], 1)
        self.cache = {}

    def _build_clouds(self, x, y, cover):
        count = round(1 / self.unit[0])
        noise = cloud_noise(np.arange(count)[None] / count, y[:, :1])
        slope_x = (np.roll(noise, -1, 1) - np.roll(noise, 1, 1)) * count / 2
        slope_y = np.gradient(noise, self.unit[1], axis=0)
        self.cloud_fields = (noise - noise.mean(), slope_x, slope_y)
        self.cloud_mean = noise.mean()
        self.cloud_at = (x[0] + self.x_offset) * count
        d = np.maximum(self.reach[:self.top], 1e-6)
        self.toward = (MOON_X - x) / d, (MOON_Y - y) / d
        self.cover, self.moon_near, self.moon_close = cover, np.exp(-d / 0.55), 0.3 * np.exp(-d / 0.20)

    def _sample_clouds(self, shift: float):
        count = self.cloud_fields[0].shape[1]
        at = self.cloud_at - shift * count
        left = np.floor(at).astype(np.int64)
        part = at - left
        left, right = left % count, (left + 1) % count
        return [a[:, left] * (1 - part) + a[:, right] * part for a in self.cloud_fields]

    def _clouds(self, seconds: float):
        loop = (seconds - INTRO_SECONDS) / LOOP_SECONDS % 1.0
        early, late = self._sample_clouds(CLOUD_DRIFT * loop), self._sample_clouds(CLOUD_DRIFT * (loop - 1.0))
        spread = math.hypot(1.0 - loop, loop)
        noise, slope_x, slope_y = ((1.0 - loop) * a + loop * b for a, b in zip(early, late))
        noise, slope_x, slope_y = self.cloud_mean + noise / spread, slope_x / spread, slope_y / spread
        density = smoothstep(CLOUD_COVER, CLOUD_COVER + CLOUD_SOFT, noise) * self.cover
        edge = np.clip(-0.03 * CLOUD_EDGE * (slope_x * self.toward[0] + slope_y * self.toward[1]), 0, 1)
        lit = np.clip(edge * self.moon_near + self.moon_close, 0, 1)
        return density, mix(rgb(CLOUD_DARK), rgb(CLOUD_LIT), lit), lit

    def _cells(self, x, y):
        col = np.floor((x + self.x_offset) / self.unit[0]).astype(np.int64)
        row = np.floor(y / self.unit[1]).astype(np.int64)
        ok = (col >= 0) & (col < self.cols) & (row >= 0) & (row < self.rows)
        return row * self.cols + col, ok

    def _lotus_layers(self, flower: Lotus, progress: float, rise: float):
        frames = max(20, round(BLOOM_FRAMES * flower.size))
        progress, rise = round(progress * frames) / frames, round(rise * frames) / frames
        key = (id(flower), progress, rise)
        if key not in self.cache:
            pos, color, light, kind = flower.points(progress, rise)
            tilt = flower.tilt
            layers = []
            for sign, step in ((1, 1), (-1, 2)):
                at, shade, lit, part = pos[::step], color[::step], light[::step], kind[::step]
                x = flower.anchor[0] + flower.size * at[:, 0]
                y = flower.anchor[1] + flower.size * (at[:, 2] * math.sin(tilt) - sign * at[:, 1] * math.cos(tilt))
                cell, ok = self._cells(x, y)
                near = at[ok, 2] * math.cos(tilt) + at[ok, 1] * math.sin(tilt) * sign
                near = near - near.min(initial=0.0) if near.size else near
                order = np.argsort(cell[ok] + 0.5 * near / (near.max(initial=0.0) + 1e-6))
                arrays = [a[ok][order] for a in (cell, shade, lit, part)]
                last = np.append(arrays[0][1:] != arrays[0][:-1], True)
                layers.append(tuple(a[last] for a in arrays))
            if len(self.cache) > 2 * len(self.lotuses):
                self.cache.clear()
            self.cache[key] = layers
        return self.cache[key]

    def render(self, seconds: float):
        phase = TAU * ((seconds - INTRO_SECONDS) / LOOP_SECONDS % 1.0)
        dawn = self._dawn(seconds)
        color, emit, kind = self.color * dawn[..., None], self.emit * dawn[..., None], self.kind.copy()
        density, cloud, lit = self._clouds(seconds)
        sky = dawn[:self.top, :, None]
        color[:self.top] = mix(self.color[:self.top], cloud, density) * sky
        emit[:self.top] += cloud * (CLOUD_GLOW * density * lit)[..., None] * sky
        kind[:self.top][density > 0.5] = CLOUD_M
        veil = dawn.copy()
        veil[:self.top] *= 1 - density
        seen = dawn[self.top:]
        w1, w2, w3, w4 = self.waves
        ripple = self._rings(seconds)
        wave = 0.5 + 0.3 * np.sin(w1 + 2 * phase) + 0.2 * np.sin(w2 - 3 * phase) + ripple
        glint = seen * self.path * smoothstep(0.10, 0.70, np.sin(w3 + 4 * phase) * np.sin(w4 - 5 * phase))
        glint = np.maximum(glint, RING_SHINE * np.clip(ripple, 0, None) * (0.3 + seen))
        source = self.mirror * seen[..., None]
        flat_color, flat_emit, flat_kind = color.reshape(-1, 3), emit.reshape(-1, 3), kind.ravel()
        blooms, glows, front = [], [], []
        spill = np.zeros_like(self.wy)
        for flower, flower_spill in zip(self.lotuses, self.spills):
            progress, glow, rise = flower.bloom(seconds), flower.glow(seconds, phase), flower.rise(seconds)
            blooms.append(progress)
            glows.append(glow)
            spill += flower_spill * glow
            front_layer, back_layer = self._lotus_layers(flower, progress, rise)
            front.append(self._light(front_layer, AMBIENT * rise, glow))
            r_cell, r_shade, _, _ = self._light(back_layer, AMBIENT * rise, glow)
            r_cell = r_cell - self.top * self.cols
            keep = (r_cell >= 0) & (wave.ravel()[r_cell.clip(0)] > 0.22)
            source.reshape(-1, 3)[r_cell[keep]] = REFLECTION * r_shade[keep]
        shift = np.rint(self.ripple * np.sin(w1 + 2 * phase + 1.3) + RING_SHIFT / self.unit[0] * ripple).astype(np.int64)
        cols = np.clip(np.arange(self.cols)[None] + shift, 0, self.cols - 1)
        reflected = np.take_along_axis(source, cols[..., None], axis=1)
        water = (self.water * (0.7 + 0.6 * wave)[..., None] + rgb(MOON_LIGHT) * (PATH_SHEEN * self.path * wave)[..., None]) * seen[..., None]
        water += reflected + rgb(PETAL_PINK) * (0.35 * spill)[..., None] + rgb(HORIZON_LINE) * (self.edge * seen)[..., None]
        color[self.top:] = mix(water, rgb(GLINT_COLOR), np.clip(1.4 * glint, 0, 1))
        emit[self.top:] = rgb(GLINT_COLOR) * (GLINT_GLOW * glint)[..., None] + rgb(PETAL_PINK) * (0.25 * spill)[..., None]
        emit[self.top:] += rgb(HORIZON_LINE) * (HORIZON_GLOW * self.edge * seen)[..., None]
        kind[self.top:] = np.where(glint > 0.3, GLINT_M, WATER_M)
        self._points(flat_color, flat_emit, flat_kind, self.sparks, phase, rgb(GLINT_COLOR), STAR_M, 0.8, dawn.ravel())
        self._points(flat_color, flat_emit, flat_kind, self.stars, phase, rgb(STAR_COLOR), STAR_M, 0.6, veil.ravel())
        for cell, shade, light, part in front:
            flat_color[cell], flat_emit[cell], flat_kind[cell] = shade, light, part
        self._fireflies(flat_color, flat_emit, flat_kind, seconds, phase)
        return color, kind, emit, float(np.mean(blooms)), glows[self.main]

    def _light(self, layer, ambient: float, glow: float):
        cell, base, light, part = layer
        return cell, base * (ambient + glow * light)[:, None], base * (PETAL_GLOW * glow * light)[:, None], part

    def _rings(self, seconds: float) -> np.ndarray:
        ripple = np.zeros_like(self.wy)
        for flower in self.lotuses:
            age = (seconds - flower.start) / RING_SECONDS
            strength = RING_HEIGHT * float(smoothstep(*RING_SIZES, flower.size)) * (1 - age) ** 1.5
            if not 0 < age < 1 or strength <= 0:
                continue
            depth = flower.anchor[1] - HORIZON
            d = np.hypot(self.wx - flower.anchor[0], (self.wy - depth) / (RING_FLAT * (0.5 + depth)))
            behind = (flower.size * (0.5 + RING_SPREAD * age) - d) / (RING_WAVELENGTH * flower.size)
            packet = np.exp(-((behind - 1.2) / 1.2) ** 2) * smoothstep(-0.4, 0.0, behind)
            ripple += strength * packet * np.sin(TAU * behind) / np.sqrt(1 + d / flower.size)
        return ripple

    def _points(self, color, emit, kind, spots, phase, tint, part, gain, dawn):
        x, y, rate, offset = spots.T
        cell, ok = self._cells(x, y)
        shine = smoothstep(0.55, 1.0, 0.5 + 0.5 * np.sin(rate * phase + offset)) * gain * dawn[cell.clip(0, len(dawn) - 1)]
        ok &= (shine > 0.05) & (kind[cell.clip(0, len(kind) - 1)] != PETAL_M)
        color[cell[ok]] = np.maximum(color[cell[ok]], tint * shine[ok, None])
        emit[cell[ok]] += tint * (SPARK_GLOW * shine[ok])[:, None]
        kind[cell[ok]] = part

    def _fireflies(self, color, emit, kind, seconds, phase):
        x0, y0, radius, fx, fy, ax, ay, rate, start = self.flies.T
        x = x0 + radius * np.sin(fx * phase + ax)
        y = y0 + 0.5 * radius * np.sin(fy * phase + ay)
        shine = (0.65 + 0.35 * np.sin(rate * phase + ax)) * smoothstep(start, start + 0.8, seconds)
        size = 0.8 + 0.9 * (y - 0.80)
        for dx, dy, weight in ((0, 0, 1.0), (1, 0, 0.35), (-1, 0, 0.35), (0, 1, 0.35), (0, -1, 0.35)):
            cell, ok = self._cells(x + dx * self.unit[0], y + dy * self.unit[1])
            strength = shine * np.clip(size - (weight < 1) * 0.6, 0, 1) * weight
            ok &= strength > 0.05
            color[cell[ok]] = np.maximum(color[cell[ok]], rgb(FIREFLY_COLOR) * strength[ok, None])
            emit[cell[ok]] += rgb(FIREFLY_COLOR) * (FIREFLY_GLOW * strength[ok])[:, None]
            kind[cell[ok]] = FIREFLY_M

    def _dawn(self, seconds: float) -> np.ndarray:
        return smoothstep(0.0, DAWN_SECONDS, seconds - DAWN_SPREAD * self.reach)


def load_font(size: int, bold: bool = False) -> pygame.font.Font:
    return pygame.font.Font(pygame.font.match_font(FONT_NAMES, bold=bold), size)


class Painter:
    def __init__(self, width: int, height: int):
        self.k = height / 1920.0
        self.size = (width, height)
        self.canvas = pygame.Surface(self.size, 0, 32)
        size = max(8, round(CHAR_SIZE * self.k))
        font = load_font(size, BOLD)
        self.cell_w = font.size("0")[0]
        self.cell_h = max(1, round(size * LINE_HEIGHT))
        self.hud_font = load_font(max(11, round(HUD_SIZE * self.k)))
        self.scene = Scene(width, height, self.cell_w, self.cell_h)
        self.grid_size = (self.scene.cols * self.cell_w, self.scene.rows * self.cell_h)
        self.mask = pygame.Surface(self.grid_size, 0, 32)
        self._build_atlas(font)

    def _build_atlas(self, font: pygame.font.Font) -> None:
        chars = sorted(set(" " + "".join(RAMPS)))
        self.blank = chars.index(" ")
        self.atlas = np.zeros((len(chars), self.cell_w, self.cell_h), np.uint32)
        for i, ch in enumerate(chars):
            cell = pygame.Surface((self.cell_w, self.cell_h), 0, 32)
            glyph = font.render(ch, True, (255, 255, 255))
            cell.blit(glyph, (0, (self.cell_h - glyph.get_height()) // 2))
            ink = pygame.surfarray.array3d(cell)[:, :, 0] / 255.0
            fill = 0.0 if ch == " " else CELL_FILL
            self.atlas[i] = np.rint(255 * (fill + (1 - fill) * ink)).astype(np.uint32) * 0x010101
        self.ramp_len = np.array([len(r) for r in RAMPS])
        self.ramps = np.zeros((len(RAMPS), self.ramp_len.max()), np.int64)
        for i, ramp in enumerate(RAMPS):
            self.ramps[i, :len(ramp)] = [chars.index(c) for c in ramp]

    def draw(self, seconds: float) -> pygame.Surface:
        color, kind, emit, bloom, glow = self.scene.render(seconds)
        color = np.clip(color * BRIGHTNESS, 0, 255)
        light = color @ LUMA
        level = np.clip(light / 255.0 * CHAR_GAIN, 0, 0.999)
        char = self.ramps[kind, (level * self.ramp_len[kind]).astype(np.int64)]
        char[light < 6] = self.blank
        pixels = self.atlas[char.T].transpose(0, 2, 1, 3).reshape(self.grid_size)
        pygame.surfarray.blit_array(self.mask, pixels)
        tint = pygame.surfarray.make_surface(color.astype(np.uint8).transpose(1, 0, 2))
        tint = pygame.transform.scale(tint, self.grid_size).convert(self.mask)
        self.mask.blit(tint, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        self.canvas.fill(BACKGROUND)
        self.canvas.blit(self._glow(emit), (0, 0))
        self.canvas.blit(self.mask, (0, 0), special_flags=pygame.BLEND_RGB_MAX)
        self._draw_hud(bloom, min(glow, 1.0), int((char != self.blank).sum()))
        return self.canvas

    def _glow(self, emit: np.ndarray) -> pygame.Surface:
        light = sum(gain * soft_glow(emit, radius) for radius, gain in zip(GLOW_RADII, GLOW_GAINS))
        image = np.clip(rgb(BACKGROUND) + light, 0, 255).astype(np.uint8).transpose(1, 0, 2)
        return pygame.transform.smoothscale(pygame.surfarray.make_surface(image), self.grid_size)

    def _draw_hud(self, bloom: float, glow: float, letters: int) -> None:
        font, margin = self.hud_font, round(HUD_MARGIN * self.k)
        line = round(font.get_linesize() * 1.25)
        lines = ((USERNAME, HUD_COLOR),
                 (f"bloom {bloom:4.0%}   glow {glow:4.0%}", HUD_DIM),
                 (f"letters {letters:,}", HUD_DIM))
        top = self.size[1] - margin - line * len(lines)
        shadow = max(1, round(2 * self.k))
        for i, (s, color) in enumerate(lines):
            self.canvas.blit(font.render(s, True, BACKGROUND), (margin + shadow, top + i * line + shadow))
            self.canvas.blit(font.render(s, True, color), (margin, top + i * line))


class Exporter:
    MODES = {
        "lossless": ("libx264rgb", "rgb24", ["-qp", "0", "-preset", "veryfast"]),
        "social": ("libx264", "yuv420p",
                   ["-crf", "14", "-preset", "medium", "-movflags", "+faststart"]),
    }

    def __init__(self, mode: str):
        import imageio.v2 as imageio
        codec, pixfmt, params = self.MODES[mode]
        self.total = round((INTRO_SECONDS + LOOP_SECONDS) * FPS)
        self.index = 0
        script = Path(__file__).resolve()
        suffix = "" if mode == "social" else f"_{mode}"
        folder = script.parents[1] / VIDEO_FOLDER
        folder.mkdir(exist_ok=True)
        self.path = folder / f"{script.stem}{suffix}.mp4"
        self.temp = self.path.with_suffix(".part.mp4")
        self.writer = imageio.get_writer(str(self.temp), fps=FPS, codec=codec, quality=None,
                                         pixelformat=pixfmt, macro_block_size=2,
                                         ffmpeg_params=params)

    def step(self, painter: Painter) -> bool:
        canvas = painter.draw(self.index / FPS)
        self.writer.append_data(pygame.surfarray.array3d(canvas).swapaxes(0, 1).copy())
        self.index += 1
        if self.index < self.total:
            return False
        self.writer.close()
        self.temp.replace(self.path)
        return True

    def cancel(self) -> None:
        self.writer.close()
        self.temp.unlink(missing_ok=True)


def start_export(mode: str) -> Exporter | None:
    try:
        return Exporter(mode)
    except ImportError:
        print('Video kaydı için: py -m pip install "imageio[ffmpeg]"')
    except (OSError, RuntimeError) as err:
        print(f"Kayıt başlatılamadı: {err}")
    return None


def open_window(width: int, height: int) -> pygame.Surface:
    desk_w, desk_h = pygame.display.get_desktop_sizes()[0]
    fit = min(1.0, desk_w * 0.95 / width, desk_h * 0.88 / height)
    return pygame.display.set_mode((round(width * fit), round(height * fit)), pygame.RESIZABLE)


def fit_size(window: pygame.Surface, width: int, height: int) -> tuple[int, int]:
    w, h = window.get_size()
    fit = min(w / width, h / height)
    return max(284, round(width * fit)), max(160, round(height * fit))


def present(window: pygame.Surface, canvas: pygame.Surface, size: tuple[int, int]) -> None:
    if canvas.get_size() != size:
        canvas = pygame.transform.smoothscale(canvas, size)
    w, h = window.get_size()
    window.fill(BACKGROUND)
    window.blit(canvas, ((w - size[0]) // 2, (h - size[1]) // 2))
    pygame.display.flip()


def run_interactive(width: int, height: int) -> None:
    window = open_window(width, height)
    title = Path(__file__).name
    pygame.display.set_caption(title)
    painter = Painter(*fit_size(window, width, height))
    export_painter: Painter | None = None
    clock = pygame.time.Clock()
    seconds, paused = 0.0, False
    exporter: Exporter | None = None
    clock.tick()

    while True:
        for event in pygame.event.get():
            escape = event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            if event.type == pygame.QUIT or (escape and exporter is None):
                if exporter:
                    exporter.cancel()
                return
            if event.type != pygame.KEYDOWN:
                continue
            if escape:
                exporter.cancel()
                exporter = None
                pygame.display.set_caption(f"{title} - kayıt iptal edildi")
            elif exporter is None:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    seconds = 0.0
                elif event.key == pygame.K_s:
                    exporter = start_export("social" if event.mod & pygame.KMOD_SHIFT else "lossless")
                    if exporter is None:
                        pygame.display.set_caption(f"{title} - kayıt başlatılamadı (terminale bakın)")

        size = fit_size(window, width, height)
        if exporter:
            export_painter = export_painter or Painter(width, height)
            done = exporter.step(export_painter)
            pygame.display.set_caption(f"{title} - kayıt {exporter.index}/{exporter.total}")
            if done:
                print(f"Kaydedildi: {exporter.path}")
                pygame.display.set_caption(f"{title} - kaydedildi: {exporter.path.name}")
                exporter = None
            present(window, export_painter.canvas, size)
            clock.tick()
            continue

        dt = min(clock.tick(FPS) / 1000.0, 0.1)
        if not paused:
            seconds += dt
        if painter.size != size:
            painter = Painter(*size)
        present(window, painter.draw(seconds), size)


def run_export(width: int, height: int, mode: str) -> None:
    pygame.display.set_mode((1, 1), pygame.HIDDEN)
    exporter = start_export(mode)
    if exporter is None:
        raise SystemExit(1)
    try:
        painter = Painter(width, height)
        while not exporter.step(painter):
            print(f"\rkare {exporter.index}/{exporter.total}", end="", flush=True)
    except BaseException:
        exporter.cancel()
        raise
    print(f"\nKaydedildi: {exporter.path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Dolunaylı gece gölünde içten ışıyarak açan lotus (16:9)")
    parser.add_argument("--scale", type=float, default=VIDEO_SCALE, help="tuval ölçeği (2 = 4K)")
    parser.add_argument("--export", choices=tuple(Exporter.MODES), help="tam döngüyü kaydet ve çık")
    args = parser.parse_args()
    if not 0.2 <= args.scale <= 4.0:
        parser.error("--scale 0.2 ile 4 arasında olmalı")
    width, height = (2 * round(v * args.scale / 2) for v in (WIDTH, HEIGHT))

    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        if args.export:
            run_export(width, height, args.export)
        else:
            run_interactive(width, height)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()