"""
Terraria Weapon Modifier Calculator
====================================
A GUI tool for calculating weapon statistics after applying a modifier (prefix).
Covers all weapon types: Melee, Ranged, Magic, Summon.
Game version: Terraria 1.4.5 (Desktop)

Requires only Python standard library (tkinter).
"""

import tkinter as tk
from tkinter import ttk, font
import math
import difflib

# ─────────────────────────────────────────────────────────────────────────────
# COLOUR PALETTE  –  Terraria Overworld / Surface biome theme
# ─────────────────────────────────────────────────────────────────────────────
C = {
    # Sky & horizon
    "sky_top":      "#5B9BD5",   # deep daytime sky blue
    "sky_mid":      "#7EC8E3",   # lighter sky
    "sky_horizon":  "#B0DFF0",   # pale horizon haze

    # Ground / earth tones
    "dirt":         "#7A5230",   # rich dirt brown
    "dirt_light":   "#9B6B3E",   # lighter dirt/clay
    "grass":        "#5A9E32",   # bright surface grass green
    "grass_dark":   "#3D7020",   # deeper grass shadow

    # Stone / rock
    "stone":        "#8C8C8C",   # stone grey
    "stone_dark":   "#5A5A5A",   # darker stone

    # UI surface colours
    "panel_bg":     "#1A3A5C",   # deep night-sky panel background
    "panel_mid":    "#1E4A6E",   # slightly lighter panel
    "panel_light":  "#235480",   # highlighted panel
    "border":       "#4A9ECC",   # sky-blue border / accent
    "border_dark":  "#2A6A99",   # darker border

    # Text colours
    "text_title":   "#FFE87C",   # Terraria golden title text
    "text_bright":  "#E8F4FC",   # near-white bright text
    "text_normal":  "#C5DFF0",   # soft blue-white body text
    "text_muted":   "#7AAEC8",   # muted / label text
    "text_warn":    "#FFB347",   # warning orange
    "text_error":   "#FF6B6B",   # error red

    # Stat change colours
    "stat_pos":     "#7DFF7D",   # positive stat – bright green
    "stat_neg":     "#FF6B6B",   # negative stat – red
    "stat_neu":     "#C5DFF0",   # neutral / unchanged

    # Button colours
    "btn_face":     "#2A7040",   # grass-green button
    "btn_hover":    "#3A9050",   # lighter on hover
    "btn_active":   "#1A5030",   # pressed
    "btn_text":     "#FFFFFF",

    # Separator / tree colours
    "tree_bg":      "#0F2840",   # deep panel for result table
    "tree_alt":     "#142F4A",   # alternating row
    "tree_sel":     "#2A6A99",   # selected row
    "tree_head":    "#1A4060",   # header background

    # Entry / combobox
    "entry_bg":     "#0D2035",
    "entry_fg":     "#E8F4FC",
    "entry_insert": "#7EC8E3",
}

# ─────────────────────────────────────────────────────────────────────────────
# MODIFIER DATABASE
# Each modifier entry:
#   "type"  : one of "universal", "common", "melee", "ranged", "magic", "summon"
#   "dmg"   : damage multiplier delta  (e.g. 0.15 for +15%)
#   "spd"   : speed delta (positive = faster)
#   "crit"  : crit chance additive bonus (e.g. 0.05 for +5%)
#   "kb"    : knockback multiplier delta
#   "size"  : size multiplier delta  (melee only)
#   "vel"   : velocity multiplier delta (ranged only)
#   "mana"  : mana cost multiplier delta (magic only; negative = cheaper)
#   "arpen" : armor penetration flat bonus (summon only)
#   "tag"   : tag damage flat bonus (summon only)
#   "notes" : list of note strings
# ─────────────────────────────────────────────────────────────────────────────

ZERO = 0.0

MODIFIERS = {
    # ── UNIVERSAL ────────────────────────────────────────────────────────────
    "Godly":     {"type": "universal", "dmg": 0.15, "spd": ZERO, "crit": 0.05, "kb": 0.15,
                  "notes": ["Universal modifier — applies to all weapon types."]},
    "Demonic":   {"type": "universal", "dmg": 0.15, "spd": ZERO, "crit": 0.05, "kb": ZERO,
                  "notes": ["Universal modifier — applies to all weapon types."]},
    "Zealous":   {"type": "universal", "dmg": ZERO,  "spd": ZERO, "crit": 0.05, "kb": ZERO,
                  "notes": ["Universal modifier — applies to all weapon types."]},
    "Ruthless":  {"type": "universal", "dmg": 0.18, "spd": ZERO, "crit": ZERO,  "kb": -0.10,
                  "notes": ["Universal modifier — applies to all weapon types.",
                             "Best summon modifier pre-1.4.5; Fabled replaces it in 1.4.5."]},
    "Forceful":  {"type": "universal", "dmg": ZERO,  "spd": ZERO, "crit": ZERO,  "kb": 0.15,
                  "notes": ["Universal modifier — applies to all weapon types.",
                             "Identical effect to 'Strong' (different name)."]},
    "Strong":    {"type": "universal", "dmg": ZERO,  "spd": ZERO, "crit": ZERO,  "kb": 0.15,
                  "notes": ["Universal modifier — applies to all weapon types.",
                             "Identical effect to 'Forceful' (different name)."]},
    "Hurtful":   {"type": "universal", "dmg": 0.10, "spd": ZERO, "crit": ZERO,  "kb": ZERO,
                  "notes": ["Universal modifier — applies to all weapon types."]},
    "Bulky":     {"type": "universal", "dmg": 0.05, "spd": -0.15, "crit": ZERO,  "kb": 0.10,
                  "notes": ["Universal modifier — applies to all weapon types."]},
    "Annoying":  {"type": "universal", "dmg": -0.10, "spd": 0.10, "crit": ZERO,  "kb": -0.10,
                  "notes": ["Universal modifier — applies to all weapon types."]},
    "Nasty":     {"type": "universal", "dmg": 0.05, "spd": 0.10, "crit": 0.02,  "kb": -0.10,
                  "notes": ["Universal modifier — requires weapon to have at least 10 base damage."]},

    # ── COMMON ───────────────────────────────────────────────────────────────
    "Deadly":    {"type": "common", "dmg": 0.10, "spd": 0.10, "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier. For Ranged weapons a different 'Deadly (Ranged)' modifier exists.",
                             "If weapon type is Ranged, use 'Deadly (Ranged)' for the ranged-specific version."]},
    "Agile":     {"type": "common", "dmg": ZERO,  "spd": 0.10, "crit": 0.03, "kb": ZERO,
                  "notes": ["Common modifier — applies to all weapon types."]},
    "Nimble":    {"type": "common", "dmg": ZERO,  "spd": 0.10, "crit": ZERO,  "kb": ZERO,
                  "notes": ["Common modifier — applies to all weapon types."]},
    "Murderous": {"type": "common", "dmg": 0.07, "spd": 0.06, "crit": 0.03, "kb": ZERO,
                  "notes": ["Common modifier — applies to all weapon types."]},
    "Quick":     {"type": "common", "dmg": ZERO,  "spd": 0.10, "crit": ZERO,  "kb": ZERO,
                  "notes": ["Common modifier — applies to all weapon types."]},
    "Sharp":     {"type": "common", "dmg": 0.10, "spd": ZERO,  "crit": ZERO,  "kb": ZERO,
                  "notes": ["Common modifier — applies to all weapon types."]},
    "Arcane":    {"type": "common", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO,
                  "notes": ["No stat changes on weapons. Applies only to accessories (mana bonus).",
                             "⚠ This modifier has no effect on any weapon stat."]},
    "Sluggish":  {"type": "common", "dmg": ZERO,  "spd": -0.20, "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Slow":      {"type": "common", "dmg": ZERO,  "spd": -0.15, "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Lazy":      {"type": "common", "dmg": ZERO,  "spd": -0.08, "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Unhappy":   {"type": "common", "dmg": ZERO,  "spd": -0.08, "crit": ZERO, "kb": -0.10,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Awful":     {"type": "common", "dmg": -0.15, "spd": ZERO,  "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Lethargic": {"type": "common", "dmg": ZERO,  "spd": -0.12, "crit": ZERO, "kb": -0.08,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Awkward":   {"type": "common", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO,
                  "notes": ["No stat changes on weapons. Applies only to accessories.",
                             "⚠ This modifier has no effect on any weapon stat."]},
    "Deranged":  {"type": "common", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO,
                  "notes": ["No stat changes on weapons. Applies only to accessories.",
                             "⚠ This modifier has no effect on any weapon stat."]},
    "Damaged":   {"type": "common", "dmg": -0.15, "spd": ZERO, "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Shoddy":    {"type": "common", "dmg": -0.15, "spd": ZERO, "crit": ZERO, "kb": -0.15,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Broken":    {"type": "common", "dmg": -0.30, "spd": ZERO, "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types.",
                             "Severely reduces damage."]},
    "Weak":      {"type": "common", "dmg": ZERO,  "spd": ZERO, "crit": ZERO, "kb": -0.20,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Inept":     {"type": "common", "dmg": ZERO,  "spd": ZERO, "crit": -0.20, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Ignorant":  {"type": "common", "dmg": -0.08, "spd": ZERO, "crit": -0.03, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Terrible":  {"type": "common", "dmg": -0.15, "spd": -0.15, "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Dull":      {"type": "common", "dmg": -0.10, "spd": ZERO,  "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},
    "Shameful":  {"type": "common", "dmg": -0.10, "spd": ZERO,  "crit": ZERO, "kb": ZERO,
                  "notes": ["Common modifier (negative) — applies to all weapon types."]},

    # ── MELEE-SPECIFIC ────────────────────────────────────────────────────────
    "Legendary":          {"type": "melee", "dmg": 0.15, "spd": 0.10, "crit": 0.05, "kb": 0.15, "size": 0.10,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only.",
                                     "Cannot be applied to spears, flails, or yoyos.",
                                     "Best overall melee modifier."]},
    "Legendary (Terrarian)": {"type": "melee", "dmg": 0.17, "spd": ZERO, "crit": 0.08, "kb": 0.17, "size": ZERO,
                              "notes": ["Exclusive to The Terrarian yoyo. Cannot be obtained on any other weapon.",
                                        "Provides different values than the standard Legendary modifier."]},
    "Keen":               {"type": "melee", "dmg": ZERO, "spd": ZERO, "crit": 0.03, "kb": ZERO, "size": ZERO,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Superior":           {"type": "melee", "dmg": 0.10, "spd": 0.10, "crit": 0.05, "kb": ZERO, "size": ZERO,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Unpleasant":         {"type": "melee", "dmg": 0.05, "spd": -0.15, "crit": ZERO, "kb": 0.10, "size": 0.10,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Frenzying":          {"type": "melee", "dmg": ZERO, "spd": 0.10, "crit": ZERO, "kb": -0.20, "size": ZERO,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Angry":              {"type": "melee", "dmg": 0.08, "spd": ZERO, "crit": ZERO, "kb": 0.08, "size": ZERO,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Tiny":               {"type": "melee", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO, "size": -0.20,
                           "notes": ["Melee modifier (negative) — swung swords, whips, shortswords only."]},
    "Small":              {"type": "melee", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO, "size": -0.10,
                           "notes": ["Melee modifier (negative) — swung swords, whips, shortswords only."]},
    "Massive":            {"type": "melee", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO, "size": 0.18,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Large":              {"type": "melee", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO, "size": 0.12,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Light":              {"type": "melee", "dmg": ZERO, "spd": 0.15, "crit": ZERO, "kb": -0.10, "size": ZERO,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Pointy":             {"type": "melee", "dmg": 0.08, "spd": ZERO, "crit": ZERO, "kb": ZERO, "size": ZERO,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},
    "Intense":            {"type": "melee", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": 0.20, "size": ZERO,
                           "notes": ["Melee modifier — swung swords, whips, shortswords only."]},

    # ── RANGED-SPECIFIC ───────────────────────────────────────────────────────
    "Unreal":             {"type": "ranged", "dmg": 0.15, "spd": 0.10, "crit": 0.05, "kb": 0.15, "vel": 0.10,
                           "notes": ["Ranged modifier — bows, guns, repeaters, launchers.",
                                     "Best overall ranged modifier.",
                                     "Cannot be applied to weapons with 0 knockback (e.g. Minishark)."]},
    "Deadly (Ranged)":    {"type": "ranged", "dmg": 0.10, "spd": 0.05, "crit": 0.02, "kb": 0.05, "vel": 0.05,
                           "notes": ["Ranged-specific version of Deadly.",
                                     "Best modifier for ranged weapons with no knockback."]},
    "Hasty":              {"type": "ranged", "dmg": ZERO, "spd": 0.10, "crit": ZERO, "kb": ZERO, "vel": 0.15,
                           "notes": ["Ranged modifier — bows, guns, repeaters, launchers."]},
    "Rapid":              {"type": "ranged", "dmg": ZERO, "spd": 0.15, "crit": ZERO, "kb": ZERO, "vel": 0.10,
                           "notes": ["Ranged modifier — bows, guns, repeaters, launchers.",
                                     "Best modifier for Chain Gun (cannot receive Unreal)."]},
    "Intimidating":       {"type": "ranged", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": 0.10, "vel": ZERO,
                           "notes": ["Ranged modifier — bows, guns, repeaters, launchers."]},
    "Sighted":            {"type": "ranged", "dmg": ZERO, "spd": ZERO, "crit": 0.03, "kb": ZERO, "vel": ZERO,
                           "notes": ["Ranged modifier — bows, guns, repeaters, launchers."]},
    "Precise":            {"type": "ranged", "dmg": ZERO, "spd": ZERO, "crit": 0.05, "kb": ZERO, "vel": ZERO,
                           "notes": ["Ranged modifier — bows, guns, repeaters, launchers."]},

    # ── MAGIC-SPECIFIC ────────────────────────────────────────────────────────
    "Mythical":           {"type": "magic", "dmg": 0.15, "spd": 0.10, "crit": 0.05, "kb": 0.15, "mana": -0.15,
                           "notes": ["Magic modifier — requires knockback > 0 and mana cost > 3.",
                                     "Best overall magic modifier."]},
    "Masterful":          {"type": "magic", "dmg": ZERO, "spd": 0.10, "crit": ZERO, "kb": ZERO, "mana": -0.20,
                           "notes": ["Magic modifier — requires mana cost > 3."]},
    "Mystic":             {"type": "magic", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO, "mana": -0.15,
                           "notes": ["Magic modifier — requires mana cost > 3."]},
    "Adept":              {"type": "magic", "dmg": ZERO, "spd": 0.10, "crit": ZERO, "kb": ZERO, "mana": -0.10,
                           "notes": ["Magic modifier — requires mana cost > 3."]},
    "Celestial":          {"type": "magic", "dmg": ZERO, "spd": ZERO, "crit": 0.05, "kb": ZERO, "mana": -0.10,
                           "notes": ["Magic modifier — requires mana cost > 3."]},
    "Manic":              {"type": "magic", "dmg": ZERO, "spd": 0.10, "crit": ZERO, "kb": ZERO, "mana": ZERO,
                           "notes": ["Magic modifier."]},
    "Taboo":              {"type": "magic", "dmg": ZERO, "spd": 0.10, "crit": ZERO, "kb": 0.10, "mana": ZERO,
                           "notes": ["Magic modifier — requires knockback > 0."]},
    "Furious":            {"type": "magic", "dmg": 0.15, "spd": ZERO, "crit": ZERO, "kb": 0.15, "mana": ZERO,
                           "notes": ["Magic modifier — requires knockback > 0."]},

    # ── SUMMON-SPECIFIC ───────────────────────────────────────────────────────
    "Fabled":             {"type": "summon", "dmg": 0.15, "spd": ZERO, "crit": ZERO, "kb": ZERO, "arpen": 10, "tag": 3,
                           "notes": ["Summon modifier (1.4.5+). Best overall summon modifier.",
                                     "Armor Penetration and Tag Damage are flat bonuses, not percentages."]},
    "Loyal":              {"type": "summon", "dmg": 0.10, "spd": ZERO, "crit": ZERO, "kb": ZERO, "arpen": 0, "tag": 5,
                           "notes": ["Summon modifier (1.4.5+). Flat tag damage bonus."]},
    "Worthy":             {"type": "summon", "dmg": 0.10, "spd": ZERO, "crit": ZERO, "kb": 0.15, "arpen": 0, "tag": 0,
                           "notes": ["Summon modifier (1.4.5+)."]},
    "Rabid":              {"type": "summon", "dmg": 0.07, "spd": 0.06, "crit": ZERO, "kb": ZERO, "arpen": 0, "tag": 2,
                           "notes": ["Summon modifier (1.4.5+). Flat tag damage bonus."]},
    "Focused":            {"type": "summon", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO, "arpen": 15, "tag": 0,
                           "notes": ["Summon modifier (1.4.5+). Flat armor penetration bonus."]},
    "Patient":            {"type": "summon", "dmg": ZERO, "spd": 0.10, "crit": ZERO, "kb": ZERO, "arpen": 0, "tag": 0,
                           "notes": ["Summon modifier (1.4.5+). Speed affects summon cast time only."]},
    "Ballistic":          {"type": "summon", "dmg": ZERO, "spd": ZERO, "crit": ZERO, "kb": ZERO, "arpen": 5, "tag": 5,
                           "notes": ["Summon modifier (1.4.5+). Flat bonuses to both armor pen and tag damage."]},
    "Eager":              {"type": "summon", "dmg": ZERO, "spd": 0.10, "crit": ZERO, "kb": ZERO, "arpen": 0, "tag": 2,
                           "notes": ["Summon modifier (1.4.5+). Flat tag damage bonus."]},
    "Ill-Tempered":       {"type": "summon", "dmg": 0.05, "spd": ZERO, "crit": ZERO, "kb": -0.10, "arpen": 0, "tag": 3,
                           "notes": ["Summon modifier (1.4.5+). Flat tag damage bonus."]},
    "Petty":              {"type": "summon", "dmg": -0.10, "spd": ZERO, "crit": ZERO, "kb": ZERO, "arpen": 0, "tag": 8,
                           "notes": ["Summon modifier (1.4.5+). High flat tag damage bonus offsets damage penalty."]},
    "Scraggling":         {"type": "summon", "dmg": -0.08, "spd": ZERO, "crit": ZERO, "kb": ZERO, "arpen": 0, "tag": 5,
                           "notes": ["Summon modifier (1.4.5+). Flat tag damage bonus."]},
    "Skittish":           {"type": "summon", "dmg": ZERO, "spd": -0.10, "crit": ZERO, "kb": ZERO, "arpen": 0, "tag": 5,
                           "notes": ["Summon modifier (1.4.5+). Flat tag damage bonus."]},
    "Feeble":             {"type": "summon", "dmg": -0.15, "spd": ZERO, "crit": ZERO, "kb": -0.15, "arpen": 0, "tag": 0,
                           "notes": ["Summon modifier (1.4.5+, negative)."]},
}

# All modifier names for fuzzy matching
ALL_MODIFIER_NAMES = list(MODIFIERS.keys())

WEAPON_TYPES = ["Any / Unknown", "Melee (Swung)", "Ranged", "Magic", "Summon"]

TYPE_NOTES = {
    "melee": "Only applies to swung melee weapons (swords, whips) and shortswords. Not valid for spears, flails, or yoyos.",
    "ranged": "Only applies to ranged weapons (bows, guns, repeaters, launchers).",
    "magic": "Only applies to magic weapons.",
    "summon": "Only applies to summon weapons (staves, whips). New modifiers require Terraria 1.4.5+.",
    "universal": "Applies to all weapon types.",
    "common": "Applies to all weapon types.",
}

# ─────────────────────────────────────────────────────────────────────────────
# CALCULATION LOGIC
# ─────────────────────────────────────────────────────────────────────────────

def calc_modified_damage(base, delta):
    if delta == 0:
        return None
    result = math.floor(base * (1 + delta))
    return max(1, result)

def calc_modified_use_time(base, spd_delta):
    if spd_delta == 0:
        return None
    result = math.floor(base * (1 - spd_delta))
    return max(1, result)

def calc_modified_knockback(base, delta):
    if delta == 0:
        return None
    return round(base * (1 + delta), 2)

def calc_modified_size(base, delta):
    if delta == 0:
        return None
    return round(base * (1 + delta), 2)

def calc_modified_velocity(base, delta):
    if delta == 0:
        return None
    return round(base * (1 + delta), 2)

def calc_modified_mana(base, delta):
    if delta == 0:
        return None
    result = math.floor(base * (1 + delta))
    return max(1, result)

def pct_str(val):
    """Format a float delta as a percentage string."""
    if val == 0:
        return "0%"
    sign = "+" if val > 0 else ""
    return f"{sign}{round(val * 100)}%"

def fuzzy_suggest(name, n=4):
    """Return close matches from the modifier list."""
    name_lower = name.lower()
    # exact case-insensitive
    for k in ALL_MODIFIER_NAMES:
        if k.lower() == name_lower:
            return k, []
    matches = difflib.get_close_matches(name_lower,
                                        [m.lower() for m in ALL_MODIFIER_NAMES],
                                        n=n, cutoff=0.5)
    suggestions = []
    for m in matches:
        for k in ALL_MODIFIER_NAMES:
            if k.lower() == m:
                suggestions.append(k)
    return None, suggestions

# ─────────────────────────────────────────────────────────────────────────────
# GUI APPLICATION
# ─────────────────────────────────────────────────────────────────────────────

class TerrariaMCalc(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Terraria Weapon Modifier Calculator")
        self.resizable(True, True)
        self.minsize(720, 580)
        self.configure(bg=C["panel_bg"])

        # Try to set a reasonable default size
        self.geometry("820x680")

        self._build_styles()
        self._build_ui()
        self.update_idletasks()

    # ── STYLES ────────────────────────────────────────────────────────────────
    def _build_styles(self):
        style = ttk.Style(self)
        style.theme_use("default")

        # Combobox
        style.configure("TCombobox",
                         fieldbackground=C["entry_bg"],
                         background=C["panel_light"],
                         foreground=C["text_bright"],
                         arrowcolor=C["border"],
                         selectbackground=C["tree_sel"],
                         selectforeground=C["text_bright"])
        style.map("TCombobox",
                  fieldbackground=[("readonly", C["entry_bg"])],
                  foreground=[("readonly", C["text_bright"])])

        # Scrollbar
        style.configure("Vertical.TScrollbar",
                         background=C["panel_light"],
                         troughcolor=C["panel_bg"],
                         arrowcolor=C["border"])

        # Treeview (results table)
        style.configure("Results.Treeview",
                         background=C["tree_bg"],
                         foreground=C["text_normal"],
                         fieldbackground=C["tree_bg"],
                         rowheight=26,
                         font=("Consolas", 10))
        style.configure("Results.Treeview.Heading",
                         background=C["tree_head"],
                         foreground=C["text_title"],
                         font=("Consolas", 10, "bold"),
                         relief="flat")
        style.map("Results.Treeview",
                  background=[("selected", C["tree_sel"])],
                  foreground=[("selected", C["text_bright"])])
        style.map("Results.Treeview.Heading",
                  background=[("active", C["panel_light"])])

    # ── UI LAYOUT ─────────────────────────────────────────────────────────────
    def _build_ui(self):
        # ── Header bar ──────────────────────────────────────────────────────
        header = tk.Frame(self, bg=C["grass_dark"], height=54)
        header.pack(fill="x")
        header.pack_propagate(False)

        title_lbl = tk.Label(header,
                              text="⚔  Terraria Weapon Modifier Calculator  ⚔",
                              bg=C["grass_dark"],
                              fg=C["text_title"],
                              font=("Consolas", 16, "bold"))
        title_lbl.pack(side="left", padx=18, pady=10)

        sub_lbl = tk.Label(header,
                            text="v1.4.5  ·  Weapons Only",
                            bg=C["grass_dark"],
                            fg=C["grass"],
                            font=("Consolas", 9))
        sub_lbl.pack(side="right", padx=18, pady=14)

        # ── Grass stripe ────────────────────────────────────────────────────
        stripe = tk.Frame(self, bg=C["grass"], height=6)
        stripe.pack(fill="x")

        # ── Main content area ───────────────────────────────────────────────
        content = tk.Frame(self, bg=C["panel_bg"])
        content.pack(fill="both", expand=True, padx=0, pady=0)

        # Left panel (inputs)
        left = tk.Frame(content, bg=C["panel_mid"], width=280,
                         relief="flat", bd=0)
        left.pack(side="left", fill="y", padx=0, pady=0)
        left.pack_propagate(False)

        # Right panel (results)
        right = tk.Frame(content, bg=C["panel_bg"])
        right.pack(side="left", fill="both", expand=True, padx=0, pady=0)

        self._build_input_panel(left)
        self._build_result_panel(right)

        # ── Status bar ──────────────────────────────────────────────────────
        status_bar = tk.Frame(self, bg=C["dirt"], height=24)
        status_bar.pack(fill="x", side="bottom")
        status_bar.pack_propagate(False)
        self.status_var = tk.StringVar(value="Enter weapon stats and choose a modifier, then click Calculate.")
        tk.Label(status_bar, textvariable=self.status_var,
                 bg=C["dirt"], fg=C["text_muted"],
                 font=("Consolas", 8), anchor="w").pack(side="left", padx=8)

    def _build_input_panel(self, parent):
        pad = {"padx": 14, "pady": 4}

        section_lbl = tk.Label(parent, text="WEAPON STATS",
                                bg=C["panel_mid"], fg=C["text_title"],
                                font=("Consolas", 10, "bold"))
        section_lbl.pack(anchor="w", padx=14, pady=(16, 2))
        self._hsep(parent, C["border_dark"])

        # Weapon type
        self._field_label(parent, "Weapon Type")
        self.weapon_type_var = tk.StringVar(value=WEAPON_TYPES[0])
        wt_combo = ttk.Combobox(parent, textvariable=self.weapon_type_var,
                                 values=WEAPON_TYPES, state="readonly",
                                 font=("Consolas", 10))
        wt_combo.pack(fill="x", **pad)

        # Base damage
        self._field_label(parent, "Base Damage  ★")
        self.dmg_var = tk.StringVar()
        dmg_entry = self._entry(parent, self.dmg_var, "e.g. 50")
        dmg_entry.pack(fill="x", **pad)

        # Use time
        self._field_label(parent, "Base Use Time  (ticks)")
        self.spd_var = tk.StringVar()
        spd_entry = self._entry(parent, self.spd_var, "e.g. 20  (optional)")
        spd_entry.pack(fill="x", **pad)

        # Knockback
        self._field_label(parent, "Base Knockback")
        self.kb_var = tk.StringVar()
        kb_entry = self._entry(parent, self.kb_var, "e.g. 5.0  (optional)")
        kb_entry.pack(fill="x", **pad)

        # Base crit
        self._field_label(parent, "Base Crit Chance  (%)")
        self.crit_var = tk.StringVar(value="4")
        crit_entry = self._entry(parent, self.crit_var, "default: 4")
        crit_entry.pack(fill="x", **pad)

        # Mana (magic only)
        self._field_label(parent, "Base Mana Cost  (magic)")
        self.mana_var = tk.StringVar()
        mana_entry = self._entry(parent, self.mana_var, "e.g. 10  (optional)")
        mana_entry.pack(fill="x", **pad)

        # Velocity (ranged only)
        self._field_label(parent, "Base Velocity  (ranged)")
        self.vel_var = tk.StringVar()
        vel_entry = self._entry(parent, self.vel_var, "e.g. 9.0  (optional)")
        vel_entry.pack(fill="x", **pad)

        # Size (melee swung only)
        self._field_label(parent, "Base Size  (melee, default 1.0)")
        self.size_var = tk.StringVar(value="1.0")
        size_entry = self._entry(parent, self.size_var, "default: 1.0")
        size_entry.pack(fill="x", **pad)

        self._hsep(parent, C["border_dark"])

        section_lbl2 = tk.Label(parent, text="MODIFIER",
                                  bg=C["panel_mid"], fg=C["text_title"],
                                  font=("Consolas", 10, "bold"))
        section_lbl2.pack(anchor="w", padx=14, pady=(10, 2))

        self._field_label(parent, "Modifier Name  ★")
        self.mod_var = tk.StringVar()
        mod_combo = ttk.Combobox(parent, textvariable=self.mod_var,
                                  values=sorted(ALL_MODIFIER_NAMES),
                                  font=("Consolas", 10))
        mod_combo.pack(fill="x", **pad)
        # Live filter on keypress
        mod_combo.bind("<KeyRelease>", self._filter_modifier_dropdown)
        self._mod_combo = mod_combo

        # Calculate button
        btn = tk.Button(parent, text="⚡  CALCULATE",
                        command=self._calculate,
                        bg=C["btn_face"], fg=C["btn_text"],
                        font=("Consolas", 12, "bold"),
                        relief="flat", cursor="hand2",
                        activebackground=C["btn_active"],
                        activeforeground=C["btn_text"],
                        padx=8, pady=8)
        btn.pack(fill="x", padx=14, pady=(14, 6))
        btn.bind("<Enter>", lambda e: btn.config(bg=C["btn_hover"]))
        btn.bind("<Leave>", lambda e: btn.config(bg=C["btn_face"]))

        # Clear button
        clr = tk.Button(parent, text="✕  Clear",
                         command=self._clear,
                         bg=C["panel_bg"], fg=C["text_muted"],
                         font=("Consolas", 9),
                         relief="flat", cursor="hand2",
                         activebackground=C["panel_light"],
                         activeforeground=C["text_bright"])
        clr.pack(fill="x", padx=14, pady=(0, 10))

    def _build_result_panel(self, parent):
        # Modifier summary header (shown after calculate)
        self.result_header_var = tk.StringVar(value="")
        result_hdr = tk.Label(parent, textvariable=self.result_header_var,
                               bg=C["panel_bg"], fg=C["text_title"],
                               font=("Consolas", 13, "bold"),
                               anchor="w", wraplength=500, justify="left")
        result_hdr.pack(fill="x", padx=16, pady=(14, 2))

        self.result_sub_var = tk.StringVar(value="")
        result_sub = tk.Label(parent, textvariable=self.result_sub_var,
                               bg=C["panel_bg"], fg=C["text_muted"],
                               font=("Consolas", 9), anchor="w")
        result_sub.pack(fill="x", padx=16, pady=(0, 6))

        self._hsep(parent, C["border_dark"])

        # Results treeview
        tree_frame = tk.Frame(parent, bg=C["panel_bg"])
        tree_frame.pack(fill="both", expand=True, padx=12, pady=(6, 4))

        cols = ("stat", "base", "change", "modified", "detail")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings",
                                  style="Results.Treeview", selectmode="none")

        col_cfg = [
            ("stat",     "Statistic",     160, "w"),
            ("base",     "Base Value",    100, "center"),
            ("change",   "Modifier",      90,  "center"),
            ("modified", "Modified",      110, "center"),
            ("detail",   "Note",          180, "w"),
        ]
        for cid, text, width, anchor in col_cfg:
            self.tree.heading(cid, text=text, anchor=anchor)
            self.tree.column(cid, width=width, anchor=anchor, stretch=True)

        vsb = ttk.Scrollbar(tree_frame, orient="vertical",
                             command=self.tree.yview,
                             style="Vertical.TScrollbar")
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        # Tag colours
        self.tree.tag_configure("pos",  foreground=C["stat_pos"])
        self.tree.tag_configure("neg",  foreground=C["stat_neg"])
        self.tree.tag_configure("neu",  foreground=C["stat_neu"])
        self.tree.tag_configure("head", foreground=C["text_title"],
                                 background=C["tree_head"])
        self.tree.tag_configure("alt",  background=C["tree_alt"])
        self.tree.tag_configure("warn", foreground=C["text_warn"])
        self.tree.tag_configure("err",  foreground=C["text_error"])

        self._hsep(parent, C["border_dark"])

        # Notes area
        notes_lbl = tk.Label(parent, text="NOTES", bg=C["panel_bg"],
                              fg=C["text_muted"], font=("Consolas", 8, "bold"),
                              anchor="w")
        notes_lbl.pack(fill="x", padx=16, pady=(4, 0))

        self.notes_text = tk.Text(parent, height=5,
                                   bg=C["tree_bg"], fg=C["text_normal"],
                                   font=("Consolas", 9),
                                   relief="flat", state="disabled",
                                   wrap="word", insertbackground=C["border"],
                                   selectbackground=C["tree_sel"],
                                   padx=8, pady=6)
        self.notes_text.pack(fill="x", padx=12, pady=(2, 10))

    # ── HELPERS ───────────────────────────────────────────────────────────────
    def _hsep(self, parent, color):
        tk.Frame(parent, bg=color, height=1).pack(fill="x", padx=8, pady=3)

    def _field_label(self, parent, text):
        tk.Label(parent, text=text, bg=C["panel_mid"],
                 fg=C["text_muted"], font=("Consolas", 8)).pack(
            anchor="w", padx=14, pady=(6, 0))

    def _entry(self, parent, var, placeholder=""):
        e = tk.Entry(parent, textvariable=var,
                     bg=C["entry_bg"], fg=C["entry_fg"],
                     insertbackground=C["entry_insert"],
                     font=("Consolas", 10), relief="flat",
                     selectbackground=C["tree_sel"],
                     selectforeground=C["text_bright"])
        # Placeholder behaviour
        if placeholder:
            e.insert(0, placeholder)
            e.config(fg=C["text_muted"])
            def on_focus_in(event, entry=e, ph=placeholder):
                if entry.get() == ph:
                    entry.delete(0, "end")
                    entry.config(fg=C["entry_fg"])
            def on_focus_out(event, entry=e, ph=placeholder, v=var):
                if not entry.get():
                    entry.insert(0, ph)
                    entry.config(fg=C["text_muted"])
            e.bind("<FocusIn>", on_focus_in)
            e.bind("<FocusOut>", on_focus_out)
        return e

    def _filter_modifier_dropdown(self, event):
        typed = self.mod_var.get().lower()
        if not typed:
            self._mod_combo["values"] = sorted(ALL_MODIFIER_NAMES)
        else:
            filtered = [m for m in ALL_MODIFIER_NAMES if typed in m.lower()]
            self._mod_combo["values"] = sorted(filtered)

    def _get_float(self, var, placeholder=""):
        raw = var.get().strip()
        if not raw or raw == placeholder:
            return None
        try:
            return float(raw)
        except ValueError:
            return None

    def _get_int(self, var, placeholder=""):
        v = self._get_float(var, placeholder)
        return int(v) if v is not None else None

    # ── CLEAR ─────────────────────────────────────────────────────────────────
    def _clear(self):
        self.dmg_var.set("")
        self.spd_var.set("")
        self.kb_var.set("")
        self.crit_var.set("4")
        self.mana_var.set("")
        self.vel_var.set("")
        self.size_var.set("1.0")
        self.mod_var.set("")
        self.weapon_type_var.set(WEAPON_TYPES[0])
        self.result_header_var.set("")
        self.result_sub_var.set("")
        for row in self.tree.get_children():
            self.tree.delete(row)
        self._set_notes([])
        self.status_var.set("Cleared. Enter weapon stats and choose a modifier.")

    # ── CALCULATE ─────────────────────────────────────────────────────────────
    def _calculate(self):
        # Clear previous results
        for row in self.tree.get_children():
            self.tree.delete(row)
        self._set_notes([])
        self.result_header_var.set("")
        self.result_sub_var.set("")

        # ── Resolve modifier name ──────────────────────────────────────────
        raw_mod = self.mod_var.get().strip()
        if not raw_mod:
            self._show_error("Please enter a modifier name.")
            return

        exact, suggestions = fuzzy_suggest(raw_mod)
        if exact is None:
            if suggestions:
                msg = f"Unknown modifier: '{raw_mod}'\nDid you mean: {', '.join(suggestions)}?"
            else:
                msg = (f"Unknown modifier: '{raw_mod}'\n"
                       "Check spelling. Type in the box to filter the dropdown list.")
            self._show_error(msg)
            return

        mod_data = MODIFIERS[exact]
        mod_type = mod_data["type"]

        # ── Resolve weapon type ────────────────────────────────────────────
        wt_raw = self.weapon_type_var.get()
        if "Melee" in wt_raw:
            wt = "melee"
        elif "Ranged" in wt_raw:
            wt = "ranged"
        elif "Magic" in wt_raw:
            wt = "magic"
        elif "Summon" in wt_raw:
            wt = "summon"
        else:
            wt = None  # unknown

        # ── Parse inputs ──────────────────────────────────────────────────
        base_dmg  = self._get_float(self.dmg_var,  "e.g. 50")
        base_spd  = self._get_float(self.spd_var,  "e.g. 20  (optional)")
        base_kb   = self._get_float(self.kb_var,   "e.g. 5.0  (optional)")
        base_crit = self._get_float(self.crit_var, "default: 4")
        base_mana = self._get_float(self.mana_var, "e.g. 10  (optional)")
        base_vel  = self._get_float(self.vel_var,  "e.g. 9.0  (optional)")
        base_size = self._get_float(self.size_var, "default: 1.0")

        if base_dmg is None or base_dmg < 1:
            self._show_error("Base Damage is required and must be ≥ 1.")
            return

        if base_crit is None:
            base_crit = 4.0

        if base_size is None:
            base_size = 1.0

        # ── Compatibility warnings ─────────────────────────────────────────
        warnings = []
        type_label = {
            "universal": "Universal",
            "common": "Common",
            "melee": "Melee (Swung)",
            "ranged": "Ranged",
            "magic": "Magic",
            "summon": "Summon",
        }.get(mod_type, mod_type.title())

        if wt and mod_type not in ("universal", "common"):
            if mod_type != wt:
                note = TYPE_NOTES.get(mod_type, "")
                warnings.append(f"⚠ '{exact}' is a {type_label} modifier. {note}")

        # ── Build results table ────────────────────────────────────────────
        self.result_header_var.set(f"Modifier:  {exact}")
        self.result_sub_var.set(
            f"Category: {type_label}  |  Weapon Type: {wt_raw}"
        )

        rows = []
        alt = False

        def add_row(stat, base_val, delta, modified_val, note="", pct=True, invert=False):
            nonlocal alt
            if pct:
                ch_str = pct_str(delta) if delta != 0 else "—"
            else:
                # flat bonus (arpen / tag)
                ch_str = (f"+{int(delta)}" if delta > 0 else str(int(delta))) if delta != 0 else "—"

            base_str = str(base_val) if base_val is not None else "—"
            mod_str  = str(modified_val) if modified_val is not None else "—"

            colour_delta = -delta if invert else delta
            if colour_delta > 0:
                tag = ("pos", "alt") if alt else ("pos",)
            elif colour_delta < 0:
                tag = ("neg", "alt") if alt else ("neg",)
            else:
                tag = ("neu", "alt") if alt else ("neu",)

            self.tree.insert("", "end",
                              values=(stat, base_str, ch_str, mod_str, note),
                              tags=tag)
            alt = not alt

        # Damage
        d = mod_data.get("dmg", 0)
        mod_dmg = calc_modified_damage(int(base_dmg), d) if d != 0 else None
        add_row("Damage", int(base_dmg), d, mod_dmg,
                "⚠ Min 1" if mod_dmg == 1 and d < 0 else "")

        # Speed / Use Time
        s = mod_data.get("spd", 0)
        if s != 0 and base_spd is not None:
            mod_ut = calc_modified_use_time(int(base_spd), s)
            faster = mod_ut < int(base_spd)
            note_spd = "faster attack" if faster else "slower attack"
            if mod_ut == int(base_spd):
                note_spd = "⚠ No change after rounding"
                warnings.append("Speed change does not alter use time after rounding.")
            add_row("Use Time (ticks)", int(base_spd), -s, mod_ut, note_spd, invert=True)
        elif s != 0:
            add_row("Use Time (ticks)", None, -s, None, "Enter Use Time above", invert=True)

        # Crit
        c = mod_data.get("crit", 0)
        if c != 0:
            mod_crit = base_crit + c * 100
            add_row("Crit Chance (%)", f"{int(base_crit)}%",
                    c, f"{int(mod_crit)}%", "Additive bonus")

        # Knockback
        kb = mod_data.get("kb", 0)
        if kb != 0:
            if base_kb is not None:
                if base_kb == 0:
                    warnings.append("Knockback modifier cannot be applied to weapons with 0 knockback.")
                    add_row("Knockback", 0.0, kb, "N/A (0 KB)",
                            "⚠ Cannot apply KB modifier to 0-KB weapons")
                else:
                    mod_kb = calc_modified_knockback(base_kb, kb)
                    add_row("Knockback", base_kb, kb, mod_kb)
            else:
                add_row("Knockback", None, kb, None, "Enter Knockback above")

        # Size (melee)
        sz = mod_data.get("size", 0)
        if sz != 0:
            mod_size = calc_modified_size(base_size, sz)
            add_row("Weapon Size (×)", base_size, sz, mod_size,
                    "Melee swung only")

        # Velocity (ranged)
        vl = mod_data.get("vel", 0)
        if vl != 0:
            if base_vel is not None:
                mod_vel = calc_modified_velocity(base_vel, vl)
                add_row("Projectile Velocity", base_vel, vl, mod_vel, "Ranged only")
            else:
                add_row("Projectile Velocity", None, vl, None, "Enter Velocity above")

        # Mana (magic)
        mn = mod_data.get("mana", 0)
        if mn != 0:
            if base_mana is not None:
                if base_mana <= 3:
                    warnings.append("Mana modifier cannot be applied to weapons with mana cost ≤ 3.")
                    add_row("Mana Cost", int(base_mana), mn, "N/A (≤3 mana)",
                            "⚠ Mana cost too low")
                else:
                    mod_mana = calc_modified_mana(int(base_mana), mn)
                    note_mn = "⚠ Floors at 1" if mod_mana == 1 else "Reduced cost" if mn < 0 else ""
                    add_row("Mana Cost", int(base_mana), mn, mod_mana, note_mn)
            else:
                add_row("Mana Cost", None, mn, None, "Enter Mana Cost above")

        # Armor Penetration (summon flat)
        arpen = mod_data.get("arpen", 0)
        if arpen != 0:
            add_row("Armor Penetration (flat)", "0", arpen, arpen, "Summon only", pct=False)

        # Tag Damage (summon flat)
        tag = mod_data.get("tag", 0)
        if tag != 0:
            add_row("Tag Damage (flat)", "0", tag, tag, "Summon only", pct=False)

        # No-effect modifiers
        all_deltas = [
            mod_data.get(k, 0) for k in ("dmg","spd","crit","kb","size","vel","mana","arpen","tag")
        ]
        if all(v == 0 for v in all_deltas):
            self.tree.insert("", "end",
                              values=("(No weapon stat changes)", "—", "—", "—",
                                      "Accessory-only modifier"),
                              tags=("warn",))
            warnings.append("This modifier has no effect on weapon statistics.")

        # ── Notes ─────────────────────────────────────────────────────────
        notes_out = list(mod_data.get("notes", []))
        notes_out.extend(warnings)
        self._set_notes(notes_out)

        self.status_var.set(
            f"✔ Calculated '{exact}' for {wt_raw} weapon with base damage {int(base_dmg)}."
        )

    # ── NOTES TEXT AREA ───────────────────────────────────────────────────────
    def _set_notes(self, lines):
        self.notes_text.config(state="normal")
        self.notes_text.delete("1.0", "end")
        for i, line in enumerate(lines):
            tag = "warn_text" if line.startswith("⚠") else "norm_text"
            fg = C["text_warn"] if line.startswith("⚠") else C["text_normal"]
            self.notes_text.insert("end", f"• {line}\n")
        # Coloring by prefix scanning
        self.notes_text.config(state="disabled")

    # ── ERROR DISPLAY ─────────────────────────────────────────────────────────
    def _show_error(self, msg):
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.result_header_var.set("⚠  Error")
        self.result_sub_var.set("")
        for line in msg.split("\n"):
            self.tree.insert("", "end",
                              values=(line, "", "", "", ""),
                              tags=("err",))
        self._set_notes([])
        self.status_var.set(f"Error: {msg.split(chr(10))[0]}")


# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = TerrariaMCalc()
    app.mainloop()
