# 🛡️ AI Risk Sentinel (α0Ω)
Created by Zacharie SYLLA (alpha0az1omega).

[Interactive showcase](https://alpha0az1omega-sketch.github.io/ai-risk-sentinel-showcase/) · [RapidAPI](https://rapidapi.com/alpha0az1omegasketch/api/ai-risk-sentinel-systemic-contagion-sec-10-q-api/) · [Whitepaper](https://doi.org/10.5281/zenodo.25097860)

## Two-minute walkthrough

Open the showcase with `index.html` and `scenarios.js` in the same folder. It opens on NVIDIA with an imposed Nscale default and a 100-basis-point rate increase.

1. Read the NVIDIA breakdown. Initial stress of 0.3006, first-wave spillover of 0.0599, and second-wave spillover of 0.0038 give a final modeled stress score of 0.3643.
2. Change the rate slider, then select another entity using the inspector or the graph. The nine slider positions show precomputed engine results. The 4D rotation and camera controls only change the view.
3. Open the NVIDIA filing from the evidence panel. The conditional guarantee ceiling is $105 billion. Assigning that amount to one bilateral link is a modeling assumption. The seven modeled links sum to $211.4 billion in gross exposure.

## Reading the graph

| Glyph | Entity | Role |
|---|---|---|
| Σ | NVIDIA | Semiconductor supplier |
| Δ | Nscale | Default imposed in this demonstration |
| Ω | CoreWeave | GPU cloud operator |
| Θ | Nebius | AI infrastructure |
| Ψ | OpenAI | Foundation model lab |
| Φ | Anthropic | Foundation model lab |
| ∫ | Caterpillar | Equipment supplier with no modeled exposure edge in this release |

The remaining symbols identify project infrastructure. Portfolio stress scores apply only to the seven financial entities. The entropy readout summarizes the distribution of their final scores. The instability proxy combines the rate shock and raw spillovers.

## Developer and agent access

The API discovery route is `GET /`. Its free reference scenario is `GET /api/v1/public-preview`. A contribution to `POST /api/v1/bot-contribute` can earn a token for the `X-Reciprocal-Token` header. The website's bot animation illustrates the exchange without submitting a contribution.

The local Streamlit dashboard supports other initial defaults and exports the selected scenario to PDF. In the engine repository, run `python -m public_showcase.build_scenarios` after changing the model to refresh the showcase data.

## Cryptographic provenance

Historical manifests, signatures, and timestamp receipts are in `security/`. Each manifest covers the files and versions listed in it. The working showcase awaits final release verification.

## ⚖️ Proprietary Notice & Disclaimer

Copyright (c) 2026 **Zacharie SYLLA** ([alpha0az1omega](https://github.com/alpha0az1omega-sketch) — PGP Key ID: `22FF89094`). All Rights Reserved.  
*Quantitative data analytics and systemic risk modeling software. Outputs are provided for institutional research and risk engineering purposes and do not constitute regulated investment advice or a solicitation to buy or sell securities.*
