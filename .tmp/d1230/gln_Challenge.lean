import Mathlib

set_option autoImplicit false
set_option maxSynthPendingDepth 3
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 400000
set_option linter.all false

section
open Lean Meta
open private Match.matcherExt from Lean.Meta.Match.Match
open private sparseCasesOnCacheExt from Lean.Meta.Constructions.SparseCasesOn

elab "new_file" m:(ppSpace ident)? : command => do
  if let some m := m then modifyEnv (·.setMainModule m.getId)
  modifyEnv (auxLemmasExt.setState · {})
  modifyEnv (Match.matcherExt.setState · {})
  modifyEnv (sparseCasesOnCacheExt.setState · {})
end

section
new_file
set_option autoImplicit true
set_option maxSynthPendingDepth 1

open NumberField IsDedekindDomain Matrix

noncomputable section

namespace AdelicSymplecticBasics

variable (F : Type) [Field F] [NumberField F] [IsTotallyReal F]

abbrev Pl := HeightOneSpectrum (𝓞 F)

abbrev Fv (v : Pl F) := v.adicCompletion F

end AdelicSymplecticBasics

end
end

section
new_file
set_option autoImplicit true
set_option maxSynthPendingDepth 1

open Complex MeasureTheory MvPolynomial

namespace LocalFactorsTheory

def IsLaurentPolynomialInPower (q : ℝ) (f : ℂ → ℂ) : Prop :=
  ∃ (P : Polynomial ℂ) (N : ℕ), ∀ s, f s * ((q : ℂ) ^ s) ^ N = P.eval ((q : ℂ) ^ s)

end LocalFactorsTheory

end

section
new_file
set_option autoImplicit true
set_option maxSynthPendingDepth 1

open NumberField IsDedekindDomain Matrix MeasureTheory Filter
open scoped RestrictedProduct
set_option linter.unusedSectionVars false

noncomputable section

namespace SymplecticTransfer

open AdelicSymplecticBasics

section gen

variable {A : Type} [CommRing A] {n : ℕ}

instance (priority := high) glMeas {ι : Type} [Fintype ι] [DecidableEq ι] [TopologicalSpace A] :
    MeasurableSpace (GL ι A) := borel _

def normalizedHaar (H : Type) [Group H] [TopologicalSpace H] [MeasurableSpace H] (B : Set H) : Measure H :=
  Classical.epsilon fun μ : Measure H => μ.IsHaarMeasure ∧ μ B = 1

def normalizedAddHaar (H : Type) [AddGroup H] [TopologicalSpace H] [MeasurableSpace H] (B : Set H) : Measure H :=
  Classical.epsilon fun μ : Measure H => μ.IsAddHaarMeasure ∧ μ B = 1

def dg (t : Fin n → Aˣ) : GL (Fin n) A :=
  ⟨diagonal fun i => (t i).val, diagonal fun i => ((t i)⁻¹).val, by simp, by simp⟩

def Rad {ι : Type} [DecidableEq ι] (wt : ι → ℤ) (g : Matrix ι ι A) : Prop :=
  ∀ a b, wt a ≤ wt b → g a b = (1 : Matrix ι ι A) a b

def unipotentRadicalGL {ι : Type} [Fintype ι] [DecidableEq ι] (wt : ι → ℤ) (A : Type) [CommRing A] :
    Subgroup (GL ι A) := Subgroup.closure {g | Rad wt g.val}

def supA {ι : Type} [Fintype ι] [LinearOrder ι] (u : Matrix ι ι A) : A :=
  open Classical in ∑ i, ∑ j, if i ⋖ j then u i j else 0

def eA (n : ℕ) (A : Type) [CommRing A] : Fin n → A := fun i => if (i : ℕ) + 1 = n then 1 else 0

def UniT {ι : Type} [Fintype ι] [LinearOrder ι] (u : GL ι A) : Prop :=
  ∀ i j, j ≤ i → u.val i j = (1 : Matrix ι ι A) i j

def starGL (a : GL (Fin n) A) : GL (Fin n) A :=
  ⟨(a⁻¹).valᵀ.submatrix Fin.rev Fin.rev, a.valᵀ.submatrix Fin.rev Fin.rev,
    by
      refine (submatrix_mul_equiv _ _ Fin.rev Fin.revPerm Fin.rev).trans ?_
      rw [← Matrix.transpose_mul]; simp [submatrix_one_equiv Fin.revPerm, ← Fin.revPerm_apply]; exact submatrix_one_equiv Fin.revPerm,
    by
      refine (submatrix_mul_equiv _ _ Fin.rev Fin.revPerm Fin.rev).trans ?_
      rw [← Matrix.transpose_mul]; simp [submatrix_one_equiv Fin.revPerm, ← Fin.revPerm_apply]; exact submatrix_one_equiv Fin.revPerm⟩

end gen

section rep

variable {H : Type} [Group H] [TopologicalSpace H] {V : Type} [AddCommGroup V] [Module ℂ V]

def Smooth (π : Representation ℂ H V) : Prop := ∀ ξ, IsOpen {h | π h ξ = ξ}

def Irred (π : Representation ℂ H V) : Prop := Nontrivial V ∧
  ∀ W : Submodule ℂ V, (∀ h, ∀ ξ ∈ W, π h ξ ∈ W) → W = ⊥ ∨ W = ⊤

def Admis (π : Representation ℂ H V) : Prop := Smooth π ∧ ∀ J : Subgroup H, IsOpen (J : Set H) →
  ∃ W : Submodule ℂ V, FiniteDimensional ℂ W ∧ ∀ ξ, (∀ j ∈ J, π j ξ = ξ) → ξ ∈ W

def rt {X : Type} (h : H) (f : H → X) : H → X := fun g => f (g * h)

def IsRightInvariantSpace {X : Type} [AddCommGroup X] [Module ℂ X] (𝒲 : Submodule ℂ (H → X)) : Prop :=
  ∀ h, ∀ f ∈ 𝒲, rt h f ∈ 𝒲

def FSmooth {X : Type} (f : H → X) : Prop := IsOpen {h | rt h f = f}

end rep

section aut

variable {H : Type} [Group H] [TopologicalSpace H] [MeasurableSpace H]

def IsQ (Γ U : Subgroup H) (ν : Measure U) (E : Set U) : Prop :=
  ν.IsHaarMeasure ∧ IsFundamentalDomain (Γ.subgroupOf U) E ν ∧ ν E = 1 ∧ ∃ K, IsCompact K ∧ E ⊆ K

def Cuspidal (Γ : Subgroup H) (𝒩 : Set (Subgroup H)) (φ : H → ℂ) : Prop :=
  ∀ U ∈ 𝒩, ∀ ν E, IsQ Γ U ν E → ∀ g, ∫ u in E, φ (u.1 * g) ∂ν = 0

def C2 (Γ : Subgroup H) (𝒩 : Set (Subgroup H)) (μ : Measure H) (D : Set H) : Set (H → ℂ) :=
  {φ | Continuous φ ∧ (∀ γ ∈ Γ, ∀ g, φ (γ * g) = φ g) ∧ MemLp φ 2 (μ.restrict D) ∧ Cuspidal Γ 𝒩 φ}

def ClosedInv (Γ : Subgroup H) (𝒩 : Set (Subgroup H)) (μ : Measure H) (D : Set H)
    (σ : Submodule ℂ (H → ℂ)) : Prop := (σ : Set (H → ℂ)) ⊆ C2 Γ 𝒩 μ D ∧ IsRightInvariantSpace σ ∧
  ∀ φ ∈ C2 Γ 𝒩 μ D, (∀ ε : ENNReal, 0 < ε → ∃ φ' ∈ σ, eLpNorm (φ - φ') 2 (μ.restrict D) < ε) → φ ∈ σ

def CuspRep (Γ : Subgroup H) (𝒩 : Set (Subgroup H)) (μ : Measure H) (D : Set H)
    (σ : Submodule ℂ (H → ℂ)) : Prop := ClosedInv Γ 𝒩 μ D σ ∧ σ ≠ ⊥ ∧
  ∀ σ' ≤ σ, ClosedInv Γ 𝒩 μ D σ' → σ' = ⊥ ∨ σ' = σ

structure URep (H : Type) [Group H] [TopologicalSpace H] where
  E : Type
  [nac : NormedAddCommGroup E]
  [innerProductStructure : InnerProductSpace ℂ E]
  [cpl : CompleteSpace E]
  ρ : H →* (E ≃ₗᵢ[ℂ] E)
  cont : ∀ x, Continuous fun g => ρ g x
  nontriv : Nontrivial E
  irr : ∀ W : Submodule ℂ E, IsClosed (W : Set E) → (∀ g, ∀ x ∈ W, ρ g x ∈ W) → W = ⊥ ∨ W = ⊤

attribute [instance] URep.nac URep.innerProductStructure URep.cpl

def URep.IsKFiniteVector (σ : URep H) (K : Set H) (u : σ.E) : Prop :=
  FiniteDimensional ℂ (Submodule.span ℂ ((fun k => σ.ρ k u) '' K))

def URep.co (σ : URep H) (u u' : σ.E) (g : H) : ℂ := inner ℂ u' (σ.ρ g u)

end aut

section loc

variable {F : Type} [Field F] [NumberField F] (n : ℕ) (v : Pl F)

instance (priority := high) fvMeas : MeasurableSpace (Fv F v) := borel _

def qv : ℝ := Ideal.absNorm v.asIdeal

def unif : (Fv F v)ˣ := Classical.epsilon fun x => ‖x.val‖ = (qv v)⁻¹

def IsIntegralMatrix₃ {ι κ : Type} (g : Matrix ι κ (Fv F v)) : Prop := ∀ i j, ‖g i j‖ ≤ 1

def IntegralGLSubgroup (ι : Type) [Fintype ι] [DecidableEq ι] : Subgroup (GL ι (Fv F v)) :=
  Subgroup.closure {g | IsIntegralMatrix₃ v g.val ∧ IsIntegralMatrix₃ v (g⁻¹).val}

def tμ (μ : Fin n → ℤ) : GL (Fin n) (Fv F v) := dg fun i => unif v ^ μ i

def SchwartzBruhatSpace : Submodule ℂ ((Fin n → Fv F v) → ℂ) where
  carrier := {Φ | IsLocallyConstant Φ ∧ HasCompactSupport Φ}
  zero_mem' := ⟨IsLocallyConstant.const 0, HasCompactSupport.zero⟩
  add_mem' := fun a b => ⟨a.1.add b.1, a.2.add b.2⟩
  smul_mem' := fun c _ a => ⟨a.1.comp (c • ·), a.2.smul_left⟩

def integralVectorHaar : Measure (Fin n → Fv F v) := normalizedAddHaar _ {x | ‖x‖ ≤ 1}

end loc

structure Blocks (n : ℕ) where
  r : ℕ
  blk : Fin n → Fin r
  mono : Monotone blk
  surj : Function.Surjective blk

abbrev Blocks.B {n : ℕ} (β : Blocks n) (i : Fin β.r) := {a : Fin n // β.blk a = i}

def Blocks.HasLeviComponent {n : ℕ} (β : Blocks n) {A : Type} [CommRing A] (l : ∀ i, GL (β.B i) A)
    (p : GL (Fin n) A) : Prop := (∀ a b, β.blk b < β.blk a → p.val a b = 0) ∧
  ∀ i (a b : β.B i), p.val a.1 b.1 = (l i).val a b

def Blocks.rho {n : ℕ} (β : Blocks n) (i : Fin β.r) : ℂ :=
  (((Finset.univ.filter fun a => i < β.blk a).card : ℂ) - (Finset.univ.filter fun a => β.blk a < i).card) / 2

def Ind {n : ℕ} (β : Blocks n) {A : Type} [CommRing A] [TopologicalSpace A] (ab : A → ℝ) {Y : Type}
    [AddCommGroup Y] [Module ℂ Y] (ρ : (∀ i, GL (β.B i) A) → Module.End ℂ Y) (z : Fin β.r �