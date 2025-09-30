from typing import Optional, Dict, List
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Genome360 Serverless", version="0.1")

# ---------- Schemas ----------
class GenomicData(BaseModel):
    snps: Dict[str, int] = Field(default_factory=dict)
    key_gene_variants: Dict[str, int] = Field(default_factory=dict)
    cnv_count: Optional[int] = 0
    polygenic_risk_score: Optional[float] = 0.0

class Biomarkers(BaseModel):
    cholesterol_total: Optional[float] = None
    hdl: Optional[float] = None
    ldl: Optional[float] = None
    triglycerides: Optional[float] = None
    glucose_fasting: Optional[float] = None
    hba1c: Optional[float] = None
    systolic_bp: Optional[float] = None
    diastolic_bp: Optional[float] = None
    comorbidities: List[str] = Field(default_factory=list)
    family_history: List[str] = Field(default_factory=list)

class LifestyleEnv(BaseModel):
    diet_quality: Optional[int] = Field(default=3, ge=1, le=5)
    physical_activity_hours_per_week: Optional[float] = 0.0
    smoking_status: Optional[str] = Field(default="never")  # never|former|current
    alcohol_units_per_week: Optional[float] = 0.0
    stress_level: Optional[int] = Field(default=3, ge=1, le=5)
    sleep_hours: Optional[float] = 7.0
    pollution_exposure_index: Optional[int] = Field(default=3, ge=1, le=5)

class Pharmacogenomics(BaseModel):
    cyp2d6_metabolizer: Optional[str] = Field(default="normal")   # poor|intermediate|normal|ultrarapid
    cyp2c19_metabolizer: Optional[str] = Field(default="normal")
    cyp3a4_activity: Optional[int] = Field(default=3, ge=1, le=5)
    abcb1_variant: Optional[int] = Field(default=0)  # 0/1
    receptor_mutations: Dict[str, int] = Field(default_factory=dict)  # e.g., {"EGFR_L858R":1}

class PredictRequest(BaseModel):
    genomic: GenomicData
    biomarkers: Biomarkers
    lifestyle: LifestyleEnv
    pharmacogenomics: Pharmacogenomics

# ---------- Helpers ----------
def encode_cat(value: Optional[str], mapping: Dict[str, int], default=0) -> int:
    if value is None:
        return default
    return mapping.get(value.lower(), default)

def clamp01(x: float) -> float:
    return 0.0 if x < 0 else 1.0 if x > 1 else x

# ---------- Heuristic model (lightweight) ----------
def compute_probability(req: PredictRequest) -> float:
    prs = float(req.genomic.polygenic_risk_score or 0.0)
    hba1c = float(req.biomarkers.hba1c or 0.0)
    ldl = float(req.biomarkers.ldl or 0.0)
    stress = float(req.lifestyle.stress_level or 3)
    pollution = float(req.lifestyle.pollution_exposure_index or 3)
    smoking = float(encode_cat(req.lifestyle.smoking_status, {"never":0,"former":1,"current":2}, 0))

    # Bonus risk for key variants and receptor mutations
    variant_bonus = 0.0
    for gene, flag in (req.genomic.key_gene_variants or {}).items():
        if flag:
            variant_bonus += 0.25
    for mut, flag in (req.pharmacogenomics.receptor_mutations or {}).items():
        if flag:
            variant_bonus += 0.15

    # Metabolizer adjustments (proxy for pharmacogenomic risk interaction)
    cyp2d6 = encode_cat(req.pharmacogenomics.cyp2d6_metabolizer, {"poor":0,"intermediate":1,"normal":2,"ultrarapid":3}, 2)
    cyp2c19 = encode_cat(req.pharmacogenomics.cyp2c19_metabolizer, {"poor":0,"intermediate":1,"normal":2,"ultrarapid":3}, 2)
    pharm_adj = 0.05 * (3 - cyp2d6) + 0.05 * (3 - cyp2c19)  # poorer metabolism -> slightly higher risk

    # Simple linear scoring; scale to [0,1]
    score = (
        0.40 * prs +
        0.20 * hba1c +
        0.10 * (ldl / 100.0) +
        0.10 * stress +
        0.08 * smoking +
        0.07 * pollution +
        variant_bonus +
        pharm_adj
    )
    prob = clamp01(score / 10.0)
    return prob

@app.post("/api/predict")
def predict(req: PredictRequest):
    prob = compute_probability(req)
    pred = 1 if prob >= 0.5 else 0
    return {"prediction": pred, "probability": prob}
