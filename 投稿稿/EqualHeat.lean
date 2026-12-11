import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Supplement to *Spatial Repulsion as a Model of Gravity*.

At the fixed calibration radius set t = λ/λ_K. The local response equation
becomes drive n t = a E, and the force magnitude is b t, where
a = γ₍g,0₎/(g_ref r_*² λ_K) and b = m_probe g_ref λ_K are positive.
The three states below use the same constants and the same retained heat Q.

Reproduce with Lean 4.12.0 and mathlib v4.12.0 (809c3fb3):
from a checkout of that mathlib release, run
  lake exe cache get Mathlib/Analysis/Convex/SpecificFunctions/Basic.lean Mathlib/Tactic/Linarith.lean Mathlib/Tactic/Ring.lean
  lake env lean /path/to/EqualHeat.lean
-/

namespace EqualHeat

noncomputable def drive (n t : ℝ) : ℝ := t * (1 + t ^ n)

private theorem drive_eq {n t : ℝ} (ht : 0 < t) :
    drive n t = t + t ^ (n + 1) := by
  rw [drive, Real.rpow_add_one ht.ne']
  ring

private theorem drive_le {n x y : ℝ} (hn : 0 < n) (hx : 0 < x) (hxy : x ≤ y) :
    drive n x ≤ drive n y := by
  rw [drive_eq hx, drive_eq (lt_of_lt_of_le hx hxy)]
  exact add_le_add hxy (Real.rpow_le_rpow hx.le hxy (by linarith))

/-- For three positive equilibrium loads satisfying the candidate response,
    both equal heat inputs increase force, with a strictly smaller second gain. -/
theorem second_gain_lt_first
    {n a b E Q t₀ t₁ t₂ : ℝ}
    (hn : 0 < n) (ha : 0 < a) (hb : 0 < b) (hQ : 0 < Q)
    (ht₀ : 0 < t₀) (ht₁ : 0 < t₁) (ht₂ : 0 < t₂)
    (h₀ : drive n t₀ = a * E)
    (h₁ : drive n t₁ = a * (E + Q))
    (h₂ : drive n t₂ = a * (E + 2 * Q)) :
    0 < b * t₂ - b * t₁ ∧ b * t₂ - b * t₁ < b * t₁ - b * t₀ := by
  have hstep := mul_pos ha hQ
  have h₀₁ : t₀ < t₁ := by
    by_contra! h
    nlinarith [drive_le hn ht₁ h]
  have h₁₂ : t₁ < t₂ := by
    by_contra! h
    nlinarith [drive_le hn ht₂ h]
  -- Equal energy steps put drive(t₁) at the average of the endpoint drives.
  have hequal : drive n t₁ = (drive n t₀ + drive n t₂) / 2 := by
    rw [h₀, h₁, h₂]
    ring
  -- Strict convexity puts the drive at the midpoint load below that average.
  have hpow := (strictConvexOn_rpow (show 1 < n + 1 by linarith)).2
    (show t₀ ∈ Set.Ici (0 : ℝ) from ht₀.le)
    (show t₂ ∈ Set.Ici (0 : ℝ) from ht₂.le) (h₀₁.trans h₁₂).ne
    (show (0 : ℝ) < 1 / 2 by norm_num) (show (0 : ℝ) < 1 / 2 by norm_num)
    (by norm_num)
  simp only [smul_eq_mul] at hpow
  have hmid : 1 / 2 * t₀ + 1 / 2 * t₂ < t₁ := by
    by_contra! h
    have hle := drive_le hn ht₁ h
    rw [hequal, drive_eq ht₀, drive_eq ht₂,
      drive_eq (show 0 < 1 / 2 * t₀ + 1 / 2 * t₂ by linarith)] at hle
    linarith
  constructor
  · exact sub_pos.mpr (mul_lt_mul_of_pos_left h₁₂ hb)
  · have hdiff : t₂ - t₁ < t₁ - t₀ := by linarith
    simpa only [mul_sub] using mul_lt_mul_of_pos_left hdiff hb

#print axioms second_gain_lt_first

end EqualHeat
