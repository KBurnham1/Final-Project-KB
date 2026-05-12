# Terraria Weapon Modifier Calculator — Program Specification

## Overview

This program calculates the modified statistics of a Terraria weapon after a given modifier (prefix) is applied. The user inputs a base damage value and a modifier name; the program outputs every stat that changes as a result, showing both the percentage change and the final calculated value.

The program covers **weapons only** — it does not handle tools, armor, or accessories.

---

## Scope and Assumptions

- Target game version: **Terraria 1.4.5 (Desktop, current)**
- All stat multipliers are applied as percentage changes to base values, then **rounded down** (floor) to the nearest integer for damage, as the game does internally. Displayed in-game percentages may differ from raw multipliers due to this rounding.
- Stats that are not affected by a modifier are shown as unchanged.
- The program does not attempt to validate whether a specific weapon *can* receive a given modifier (e.g., no-knockback weapons cannot receive knockback modifiers). This is noted in the output as a warning but does not block calculation.
- Speed is expressed as **use time** (lower = faster). When a modifier increases speed by a percentage, use time decreases by that percentage.
- Critical strike chance values shown are the **bonus** granted by the modifier, not an absolute value. Base crit for most weapons is 4%.

---

## User Interface

### Input Fields

| Field | Type | Description |
|---|---|---|
| Base Damage | Integer (≥ 1) | The weapon's unmodified damage value |
| Modifier Name | Text (case-insensitive) | The name of the modifier to apply |

Optional fields (for more complete output):

| Field | Type | Description |
|---|---|---|
| Weapon Type | Dropdown | Melee / Ranged / Magic / Summon (used to determine which stat columns are relevant) |
| Base Use Time | Integer (≥ 1) | The weapon's unmodified use time in ticks |

### Output

The program displays a results table showing each affected stat with:
- The percentage modifier applied
- The base value (if provided)
- The calculated final value (if base value was provided)

If the modifier name is not found, the program displays an error and lists all valid modifier names.

If the modifier does not affect any weapon stats (e.g., an accessory-only modifier is entered), the program notes that it is not a weapon modifier.

---

## Modifier Data

Modifiers are organized into five categories. A weapon draws from **Universal** and **Common** modifiers plus the category matching its damage type (Melee, Ranged, Magic, or Summon).

### Stat Abbreviations Used

| Abbreviation | Meaning |
|---|---|
| DMG | Damage |
| SPD | Attack speed (positive % = faster use time) |
| CRIT | Critical strike chance bonus |
| KB | Knockback |
| SIZE | Weapon size (melee swung weapons and shortswords only) |
| VEL | Projectile velocity (ranged weapons only) |
| MANA | Mana cost change (magic weapons only; negative = reduced cost) |
| ARPEN | Armor penetration (summon weapons only, 1.4.5+) |
| TAG | Summon tag damage (summon weapons only, 1.4.5+) |

---

### Universal Modifiers

Applicable to **all** weapon types.

| Modifier | DMG | SPD | CRIT | KB |
|---|---|---|---|---|
| Godly | +15% | — | +5% | +15% |
| Demonic | +15% | — | +5% | — |
| Zealous | — | — | +5% | — |
| Ruthless | +18% | — | — | -10% |
| Forceful | — | — | — | +15% |
| Strong | — | — | — | +15% |
| Hurtful | +10% | — | — | — |
| Bulky | +5% | -15% | — | +10% |
| Annoying | -10% | +10% | — | -10% |
| Nasty | +5% | +10% | +2% | -10% |

> **Note:** Forceful and Strong have identical effects but are different modifiers with different names. Nasty requires the weapon to have at least 10 base damage.

---

### Common Modifiers

Applicable to **all** weapon types. Negative modifiers are included here; they can appear on weapons from crafting drops but are less likely due to the game's mercy mechanic.

| Modifier | DMG | SPD | CRIT | KB |
|---|---|---|---|---|
| Deadly (Common) | +10% | +10% | — | — |
| Agile | — | +10% | +3% | — |
| Nimble | — | +10% | — | — |
| Murderous | +7% | +6% | +3% | — |
| Quick | — | +10% | — | — |
| Sharp | +10% | — | — | — |
| Arcane | — | — | — | — |
| Sluggish | — | -20% | — | — |
| Slow | — | -15% | — | — |
| Lazy | — | -8% | — | — |
| Unhappy | — | -8% | — | -10% |
| Awful | -15% | — | — | — |
| Lethargic | — | -12% | — | -8% |
| Awkward | — | — | — | — |
| Deranged | — | — | — | — |
| Damaged | -15% | — | — | — |
| Shoddy | -15% | — | — | -15% |
| Broken | -30% | — | — | — |
| Weak | — | — | — | -20% |
| Inept | — | — | -20% | — |
| Ignorant | -8% | — | -3% | — |
| Terrible | -15% | -15% | — | — |
| Dull | -10% | — | — | — |
| Shameful | -10% | — | — | — |

> **Note:** Arcane, Awkward, and Deranged provide no stat changes to weapons (they apply only to accessories or are placeholder entries). They should be flagged in the output.

---

### Melee Modifiers

Applicable to **swung melee weapons** (swords, whips) and **shortswords** only. Spears, flails, and yoyos cannot receive these.

| Modifier | DMG | SPD | CRIT | SIZE | KB |
|---|---|---|---|---|---|
| Legendary | +15% | +10% | +5% | +10% | +15% |
| Legendary (Terrarian) | +17% | — | +8% | — | +17% |
| Keen | — | — | +3% | — | — |
| Superior | +10% | +10% | +5% | — | — |
| Forceful | — | — | — | — | +15% |
| Broken | -30% | — | — | — | — |
| Damaged | -15% | — | — | — | — |
| Shoddy | -15% | — | — | — | -15% |
| Hurtful | +10% | — | — | — | — |
| Strong | — | — | — | — | +15% |
| Unpleasant | +5% | -15% | — | +10% | +10% |
| Weak | — | — | — | — | -20% |
| Ruthless | +18% | — | — | — | -10% |
| Frenzying | — | +10% | — | — | -20% |
| Angry | +8% | — | — | — | +8% |
| Nasty | +5% | +10% | +2% | — | -10% |
| Tiny | — | — | — | -20% | — |
| Small | — | — | — | -10% | — |
| Massive | — | — | — | +18% | — |
| Large | — | — | — | +12% | — |
| Sharp | +10% | — | — | — | — |
| Light | — | +15% | — | — | -10% |
| Pointy | +8% | — | — | — | — |
| Quick | — | +10% | — | — | — |
| Deadly (Common) | +10% | +10% | — | — | — |
| Agile | — | +10% | +3% | — | — |
| Murderous | +7% | +6% | +3% | — | — |
| Nimble | — | +10% | — | — | — |
| Sluggish | — | -20% | — | — | — |
| Slow | — | -15% | — | — | — |
| Lazy | — | -8% | — | — | — |
| Unhappy | — | -8% | — | — | -10% |
| Awful | -15% | — | — | — | — |
| Lethargic | — | -12% | — | — | -8% |
| Dull | -10% | — | — | — | — |
| Shameful | -10% | — | — | — | — |
| Intense | — | — | — | — | +20% |
| Annoying | -10% | +10% | — | — | -10% |
| Bulky | +5% | -15% | — | +10% | +10% |
| Godly | +15% | — | +5% | — | +15% |
| Demonic | +15% | — | +5% | — | — |
| Zealous | — | — | +5% | — | — |

> **Note:** The special Terrarian Legendary modifier is only obtainable on the Terrarian yoyo and provides different values than the standard Legendary.

---

### Ranged Modifiers

Applicable to **ranged weapons** (bows, guns, repeaters, launchers).

| Modifier | DMG | SPD | CRIT | VEL | KB |
|---|---|---|---|---|---|
| Unreal | +15% | +10% | +5% | +10% | +15% |
| Deadly (Ranged) | +10% | +5% | +2% | +5% | +5% |
| Hasty | — | +10% | — | +15% | — |
| Rapid | — | +15% | — | +10% | — |
| Intimidating | — | — | — | — | +10% |
| Sighted | — | — | +3% | — | — |
| Precise | — | — | +5% | — | — |
| Pointy | +8% | — | — | — | — |
| Sharp | +10% | — | — | — | — |
| Annoying | -10% | +10% | — | — | -10% |
| Nasty | +5% | +10% | +2% | — | -10% |
| Frenzying | — | +10% | — | — | -20% |
| Unpleasant | +5% | -15% | — | — | +10% |
| Lazy | — | -8% | — | — | — |
| Lethargic | — | -12% | — | -12% | -8% |
| Slow | — | -15% | — | — | — |
| Sluggish | — | -20% | — | — | — |
| Awful | -15% | — | — | — | — |
| Damaged | -15% | — | — | — | — |
| Shoddy | -15% | — | — | — | -15% |
| Broken | -30% | — | — | — | — |
| Weak | — | — | — | — | -20% |
| Unhappy | — | -8% | — | — | -10% |
| Inept | — | — | -20% | — | — |
| Ignorant | -8% | — | -3% | — | — |
| Terrible | -15% | -15% | — | — | — |
| Dull | -10% | — | — | — | — |
| Godly | +15% | — | +5% | — | +15% |
| Demonic | +15% | — | +5% | — | — |
| Ruthless | +18% | — | — | — | -10% |
| Murderous | +7% | +6% | +3% | — | — |
| Agile | — | +10% | +3% | — | — |
| Nimble | — | +10% | — | — | — |
| Deadly (Common) | +10% | +10% | — | — | — |
| Quick | — | +10% | — | — | — |
| Bulky | +5% | -15% | — | — | +10% |
| Hurtful | +10% | — | — | — | — |
| Forceful | — | — | — | — | +15% |
| Strong | — | — | — | — | +15% |
| Zealous | — | — | +5% | — | — |

> **Note:** There are **two** "Deadly" modifiers. The Common one (+10% DMG, +10% SPD) and the Ranged-specific one (+10% DMG, +5% SPD, +2% CRIT, +5% VEL, +5% KB). When a ranged weapon rolls "Deadly," it uses the Ranged version.

---

### Magic Modifiers

Applicable to **magic weapons** only.

| Modifier | DMG | SPD | CRIT | MANA | KB |
|---|---|---|---|---|---|
| Mythical | +15% | +10% | +5% | -15% | +15% |
| Masterful | — | +10% | — | -20% | — |
| Mystic | — | — | — | -15% | — |
| Adept | — | +10% | — | -10% | — |
| Celestial | — | — | +5% | -10% | — |
| Manic | — | +10% | — | — | — |
| Taboo | — | +10% | — | — | +10% |
| Furious | +15% | — | — | — | +15% |
| Intense | — | — | — | — | +20% |
| Frenzying | — | +10% | — | — | -20% |
| Unpleasant | +5% | -15% | — | — | +10% |
| Annoying | -10% | +10% | — | — | -10% |
| Nasty | +5% | +10% | +2% | — | -10% |
| Awful | -15% | — | — | — | — |
| Damaged | -15% | — | — | — | — |
| Shoddy | -15% | — | — | — | -15% |
| Broken | -30% | — | — | — | — |
| Slow | — | -15% | — | — | — |
| Sluggish | — | -20% | — | — | — |
| Lazy | — | -8% | — | — | — |
| Unhappy | — | -8% | — | — | -10% |
| Lethargic | — | -12% | — | — | -8% |
| Weak | — | — | — | — | -20% |
| Inept | — | — | -20% | — | — |
| Terrible | -15% | -15% | — | — | — |
| Dull | -10% | — | — | — | — |
| Ignorant | -8% | — | -3% | — | — |
| Shameful | -10% | — | — | — | — |
| Godly | +15% | — | +5% | — | +15% |
| Demonic | +15% | — | +5% | — | — |
| Ruthless | +18% | — | — | — | -10% |
| Murderous | +7% | +6% | +3% | — | — |
| Agile | — | +10% | +3% | — | — |
| Nimble | — | +10% | — | — | — |
| Deadly (Common) | +10% | +10% | — | — | — |
| Hurtful | +10% | — | — | — | — |
| Bulky | +5% | -15% | — | — | +10% |
| Forceful | — | — | — | — | +15% |
| Strong | — | — | — | — | +15% |
| Zealous | — | — | +5% | — | — |

> **Note:** Mythical requires the weapon to have knockback > 0 and mana cost > 3. Masterful and Adept require mana cost > 3.

---

### Summon Modifiers

Applicable to **summon weapons** (staves, whips) only. Added in 1.4.5 for the desktop version.

| Modifier | DMG | SPD | CRIT | KB | ARPEN | TAG |
|---|---|---|---|---|---|---|
| Fabled | +15% | — | — | — | +10 | +3 |
| Loyal | +10% | — | — | — | — | +5 |
| Worthy | +10% | — | — | +15% | — | — |
| Rabid | +7% | +6% | — | — | — | +2 |
| Focused | — | — | — | — | +15 | — |
| Patient | — | +10% | — | — | — | — |
| Ballistic | — | — | — | — | +5 | +5 |
| Eager | — | +10% | — | — | — | +2 |
| Ill-Tempered | +5% | — | — | -10% | — | +3 |
| Petty | -10% | — | — | — | — | +8 |
| Scraggling | -8% | — | — | — | — | +5 |
| Skittish | — | -10% | — | — | — | +5 |
| Feeble | -15% | — | — | -15% | — | — |
| Ruthless | +18% | — | — | -10% | — | — |
| Godly | +15% | — | — | +15% | — | — |
| Demonic | +15% | — | +5% | — | — | — |
| Deadly (Common) | +10% | +10% | — | — | — | — |
| Murderous | +7% | +6% | +3% | — | — | — |
| Hurtful | +10% | — | — | — | — | — |
| Nasty | +5% | +10% | +2% | -10% | — | — |
| Bulky | +5% | -15% | — | +10% | — | — |
| Forceful | — | — | — | +15% | — | — |
| Strong | — | — | — | +15% | — | — |
| Awful | -15% | — | — | — | — | — |
| Broken | -30% | — | — | — | — | — |
| Damaged | -15% | — | — | — | — | — |
| Shoddy | -15% | — | — | -15% | — | — |
| Weak | — | — | — | -20% | — | — |
| Terrible | -15% | -15% | — | — | — | — |
| Dull | -10% | — | — | — | — | — |

> **Note:** ARPEN (Armor Penetration) and TAG (Summon Tag Damage) are flat bonuses, not percentages. Most summon weapons use mana and speed only for the initial summoning, so those modifiers have limited practical effect on deployed minions.

---

## Calculation Logic

### Damage

```
Modified Damage = floor(Base Damage × (1 + DMG%))
```

Example: Base Damage = 50, Modifier = Legendary (+15% DMG)
→ floor(50 × 1.15) = floor(57.5) = **57**

### Use Time (Speed)

```
Modified Use Time = floor(Base Use Time × (1 − SPD%))
```

A higher SPD% means the weapon attacks faster (lower use time).

Example: Base Use Time = 20, Modifier = Legendary (+10% SPD)
→ floor(20 × 0.90) = floor(18) = **18**

### Knockback

```
Modified Knockback = Base Knockback × (1 + KB%)
```

Knockback is stored as a decimal; display rounded to two decimal places.

### Critical Strike Chance

```
Modified Crit Chance = Base Crit Chance + CRIT%
```

Most weapons have a base of 4%. Summon minions cannot normally crit.

### Weapon Size (Melee swung only)

```
Modified Size = Base Size × (1 + SIZE%)
```

Size is a visual and hitbox multiplier; base is 1.0 (100%).

### Projectile Velocity (Ranged only)

```
Modified Velocity = Base Velocity × (1 + VEL%)
```

### Mana Cost (Magic only)

```
Modified Mana = floor(Base Mana × (1 + MANA%))
```

MANA% is negative for cost reductions. Mana cost cannot go below 1.

### Armor Penetration / Tag Damage (Summon only, 1.4.5+)

These are **flat additions**, not percentages:
```
Modified ARPEN = Base ARPEN + ARPEN bonus
Modified TAG   = Base TAG   + TAG bonus
```

---

## Output Format

The program should display results in a clear table. Example output for Legendary on a 50-damage weapon with use time 20 and knockback 5:

```
Modifier: Legendary  |  Weapon Type: Melee (Swung)

Stat              Base      Change      Modified
─────────────────────────────────────────────────
Damage            50        +15%        57
Use Time          20        -10%        18   (faster)
Critical Chance   4%        +5%         9%
Knockback         5.0       +15%        5.75
Size              1.0       +10%        1.10

Notes:
  - Legendary is only valid for swung melee weapons and shortswords.
  - Spears, flails, and yoyos cannot receive Legendary.
```

---

## Edge Cases and Warnings

The program should display appropriate warnings in the following situations:

| Situation | Warning |
|---|---|
| Modifier affects knockback but weapon has 0 knockback | "This modifier cannot be applied to weapons with no knockback." |
| Modifier affects mana but weapon has ≤ 3 mana cost | "This modifier cannot be applied to weapons with mana cost ≤ 3." |
| Modifier affects speed but use time rounding would not change the value | "This modifier may not apply if speed change does not alter use time after rounding." |
| Modifier is melee-only but weapon type is not melee-swung | "This modifier is only available to swung melee weapons and shortswords." |
| Modifier is ranged-only but weapon type is not ranged | "This modifier is only available to ranged weapons." |
| Modifier is magic-only but weapon type is not magic | "This modifier is only available to magic weapons." |
| Modifier is summon-only but weapon type is not summon | "This modifier is only available to summon weapons." |
| Modifier name not found | "Unknown modifier. Did you mean: [list closest matches]?" |
| Negative result for damage | "Result is below 1. Terraria enforces a minimum of 1 damage." |
| Mana cost result below 1 | "Mana cost floors at 1." |

---

## Modifier Name Index

To assist with lookup and fuzzy matching, the full list of weapon-applicable modifier names (83 total, including both "Deadly" variants and both "Legendary" variants) should be stored in a searchable data structure. The name comparison should be **case-insensitive** and should support partial matches or common misspellings (e.g., "legndary" → suggest "Legendary").

The two ambiguous names are:
- **Deadly** — Prompt the user to clarify Common or Ranged if weapon type is not specified.
- **Legendary** — Prompt the user to clarify Standard or Terrarian if weapon type is not specified.

---

## Out of Scope

The following are explicitly **not** handled by this program:

- Accessory modifiers (e.g., Menacing, Lucky, Warding)
- Tool modifiers (e.g., Light for pickaxes)
- Armor or ammo
- Reforge cost calculation
- Best-modifier recommendations
- Multiplayer or PvP interactions
- Buff interactions (potions, armor set bonuses)
- Modifiers from mods (e.g., Calamity, Thorium)

---

## References

- [Terraria Official Wiki — Modifiers](https://terraria.wiki.gg/wiki/Modifiers)
- Game version: Terraria 1.4.5.x (Desktop)
