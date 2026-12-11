# -*- coding: utf-8 -*-
# Английский перевод карточек-примечаний (часть 1: орбита 3 — иммунитет, ЖКТ, витамины).
D, IN, OUT = '【DEFINITION AND ROLE】', '⬅️ INCOMING LINKS:', '➡️ OUTGOING LINKS:'
N1 = {
'b_o3_teplizumab': f'''{D}
A humanized monoclonal antibody against the CD3 receptor on T lymphocytes (FDA-approved to delay the onset of T1D, and shown to preserve C-peptide in the PROTECT trial). It causes partial depletion of aggressive CD8+ killer T cells while sparing protective Treg cells.

{IN}
• [💊 Targeted immunotherapy] Node 1.

{OUT}
• [🟠 Suppression] Depletes the pool of autoreactive CD8+ killer T cells.''',
'b_o3_gad': f'''{D}
Modern methods of immune correction in T1D: GAD-alum (injecting the GAD65 antigen into a lymph node to re-educate immunity in the HLA DR3-DQ2 genotype), Abatacept (blocking CD80/86 co-stimulation) and low-dose ATG (low-dose antithymocyte globulin to reset the T-cell arm).

{IN}
• [💊 Clinical immunotherapy] Node 1.

{OUT}
• [🟢 Immune tolerance] Shift the balance of the immune system toward Treg cells.''',
'b_o3_thymusamin': '''【DEFINITION AND ROLE — RISK ZONE】
A complex of regulatory polypeptides from bovine thymus (a supplement with no evidence base in pediatric T1D). It non-specifically stimulates the entire T-cell arm without selecting a subpopulation.

⬅️ INCOMING LINKS:
• [⚠️ External supplement] Requires great caution during an active autoimmune process.

➡️ OUTGOING LINKS:
• [🟢 Vector 1] Stimulates protective Treg cells.
• [🔴 Vector 2 — RISK] Simultaneously stimulates autoreactive CD8+ killer T cells, which may intensify insulitis.''',
'b_o3_vitd': f'''{D}
Cholecalciferol (D3) combined with menaquinone-7 (K2). Through nuclear VDR receptors on lymphocytes it suppresses pro-inflammatory Th1/Th17 cells and stimulates the maturation of protective Treg cells. Target blood 25(OH)D level is 40–60 ng/mL (avoid overdose above 80–100 ng/mL).

{IN}
• [🌿 Basic nutraceutics] Check 25(OH)D every 3–6 months.

{OUT}
• [🟢 Stimulation] Increases the pool and suppressive activity of Treg cells.''',
'd_o3_fiber': f'''{D}
Dietary fiber (vegetables, greens, cooled potatoes/grains, inulin, flax/chia seeds) that is not digested in the upper GI tract but is fermented by the microbiota into short-chain fatty acids.

{IN}
• [🥗 Basic diet] The first stage of a meal (fiber before protein and carbohydrates).

{OUT}
• [🟢 Stimulation] Activates gut L cells to release endogenous GLP-1 and to synthesize butyrate.''',
'b_o3_ritux': f'''{D}
A monoclonal antibody against the surface marker CD20 of mature B lymphocytes. It temporarily removes B cells, reducing autoantibody production and the presentation of islet antigens to T lymphocytes.

{IN}
• [💊 Targeted therapy] TrialNet studies at T1D onset.

{OUT}
• [🟠 Block] Depletes B lymphocytes and lowers the autoantibody pool.''',
'b_o2_treg': f'''{D}
Regulatory T lymphocytes (FOXP3+) and their main anti-inflammatory cytokine IL-10. They act as the natural “brake” of the immune system, suppressing autoaggression and maintaining tolerance to beta cells.

{IN}
• [🟢 Stimulation] Butyrate (SCFAs), Vitamin D3 (40–60 ng/mL), myokines (sport), GAD-alum, Abatacept and low-dose ATG.

{OUT}
• [🟠 Restraint] Suppress the activity and proliferation of CD8+ killer T cells.''',
'b_o2_cd8': f'''{D}
Autoreactive cytotoxic T lymphocytes — the main effector cells in T1D. They recognize antigens on the HLA Class I display, enter the islet of Langerhans (insulitis) and destroy beta cells using perforin and granzymes.

{IN}
• [🔴 Amplification] HLA Class I molecules, B-cell autoantibodies, bacterial LPS from the gut and ⚠️ Thymusamin.
• [🟠 Brake] Regulatory Treg cells and Teplizumab (anti-CD3).

{OUT}
• [🔴 Direct attack] Destroy beta cells.''',
'd_o3_glp1_drugs': f'''{D}
Synthetic GLP-1 receptor agonists (Liraglutide, Semaglutide) and dual GIP/GLP-1 agonists (Tirzepatide). Used in T1D research to suppress postprandial glucagon via delta cells, reduce ER stress and synergize with DYRK1A inhibitors for beta-cell division.

{IN}
• [💊 External prescription] Therapy of Nodes 3 and 4.

{OUT}
• [🟢 Stimulation] Activate GLP-1/GIP receptors on delta and beta cells.''',
'b_o3_baricitinib': f'''{D}
A combination of targeted and nutritional anti-inflammatory protection: Baricitinib (an oral JAK1/JAK2 inhibitor that preserved C-peptide in the BANDIT trial) and Omega-3 (EPA/DHA, substrate for resolvins and protectins) + Polyphenols (NF-κB block).

{IN}
• [💊🌿 Combined protection] Node 1 and Node 2.

{OUT}
• [🟠 Blockade] Cut off the cytokine signal and the intracellular JAK-STAT pathway.''',
'b_o2_autoab': f'''{D}
Specific immunoglobulins of B lymphocytes against beta-cell proteins (the tyrosine phosphatase IA-2A, islet cell antibodies ICA, glutamic acid decarboxylase GADA and the zinc transporter ZnT8A). They do not destroy cells themselves but serve as “spotters” for T cells and as markers of autoimmune activity.

{IN}
• [🟠 Suppression] Rituximab (anti-CD20) temporarily depletes B lymphocytes.

{OUT}
• [🔴 Targeting] Increase antigen presentation and point CD8+ killer T cells at the islet.''',
'b_o3_gi_enzymes': f'''{D}
Pancreatin / Creon 10,000 U (minimicrospheres of lipase, amylase and protease to compensate for exocrine pancreatic insufficiency) and Trimedat (trimebutine — a GI motility regulator and antispasmodic of the sphincter of Oddi).

{IN}
• [💊 Digestive support] The basic GI circuit.

{OUT}
• [🟢 Effect] Eliminate fermentation/putrefaction and supply full-value substrate for SCFA (butyrate) synthesis.''',
'b_o1_hlai': f'''{D}
Major histocompatibility complex class I proteins on the beta-cell surface (a “display window” for intracellular peptides). In inflammation their density rises sharply, making the beta cell a visible target for cytotoxic T lymphocytes.

{IN}
• [🔴 Antigen supply] ER stress supplies defective hybrid peptides (HIPs), and the JAK-STAT pathway boosts HLA-I assembly.

{OUT}
• [🔴 Targeting the attack] Present antigens to CD8+ killer T cells.''',
'd_o2_incretin': f'''{D}
Glucagon-like peptide-1, produced by L cells of the distal small intestine and colon in response to nutrient intake and fiber fermentation.

{IN}
• [🟢 Nutrition] Fermentable fiber, resistant starch and food sequencing.

{OUT}
• [🟢 Signal] Binds GLP-1/GIP receptors on delta and beta cells.''',
'b_o3_gi_sorb': f'''{D}
A comprehensive clean-up of the “Gut — Gallbladder — Pancreas” axis: Hofitol and Choline (bile fluidity and lecithin synthesis), Trilact (live lactobacilli — a source of acetic acid C2), Zakofalk (direct delivery of butyrate and inulin), and sorbents for LPS endotoxins (Zosterin Ultra 60%, Enterosan, Bactistatin, humic and fulvic acids).

{IN}
• [🌿 Gastro protocol] Protection of the intestinal barrier.

{OUT}
• [🟠 Block] Suppress SIBO, lower zonulin levels and cut off the flow of LPS to the pancreas.''',
'b_o2_cytokines': f'''{D}
Pro-inflammatory signaling proteins of immunity (interferon-gamma, interleukin-1 beta, tumor necrosis factor alpha). Their level spikes in acute viral infections and systemic inflammation.

{IN}
• [🟠 Brake] The vagus nerve (N. vagus) suppresses TNF-α, and Omega-3 resolvins resolve inflammation.

{OUT}
• [🔴 Activation] Switch on the intracellular JAK-STAT pathway in the beta cell.''',
'b_o1_jakstat': f'''{D}
An intracellular signaling cascade of Janus kinases (JAK1/JAK2) that carries the signal from pro-inflammatory cytokines (above all interferon-gamma) to the nucleus of the beta cell.

{IN}
• [🔴 Activation] Pro-inflammatory cytokines (IFN-γ, IL-1β, TNF-α).
• [🟠 Blockade] Baricitinib (a JAK inhibitor) and Omega-3 resolvins.

{OUT}
• [🔴 Destruction] Switches on overexpression of HLA Class I and triggers caspase apoptosis of the beta cell.''',
'd_o1_glp1r': f'''{D}
Membrane incretin receptors on delta cells. When bound by GLP-1 or GIP they activate the intracellular cAMP/PKA cascade, which stimulates the release of somatostatin.

{IN}
• [🟢 Endogenous signal] The gut's own GLP-1.
• [🟢 Pharmacology] GLP-1 receptor agonists and Tirzepatide.

{OUT}
• [🟢 Activation] Trigger somatostatin secretion by the delta cell.''',
'b_o2_butyrate': f'''{D}
Short-chain fatty acids (acetate C2, propionate C3, butyrate C4) synthesized by beneficial microbiota from dietary fiber. The main fuel for intestinal cells (colonocytes) and an epigenetic stimulator of the maturation of regulatory Treg cells.

{IN}
• [🟢 Substrate supply] Digestive enzymes (Creon), probiotics (Trilact) and Zakofalk.

{OUT}
• [🟢 Protection] Reduce intestinal permeability (zonulin) and stimulate the growth of Treg cells.''',
'c_dediff': f'''{D}
Dedifferentiated beta cells: a protective transition into a “dormant” state with a temporary shutdown of the insulin-synthesis genes (PDX1, MAFA). The cell stays alive and invisible to killer T cells but does not produce C-peptide.

{IN}
• [🔴 Stress] ER stress and chronic glucotoxicity push working beta cells into dormancy.

{OUT}
• [🟢 Redifferentiation] When TIR is kept above 70–80% and ER stress is relieved, they return to work and secrete insulin and C-peptide again.''',
'c_delta': f'''{D}
Endocrine cells of the islet of Langerhans (~5–10% of its mass) that secrete the universal inhibitory hormone somatostatin. They act as the intra-islet “conductor” that restrains excessive glucagon secretion.

{IN}
• [🟢 Stimulation] GLP-1 and GIP receptors (cAMP/PKA pathway) trigger the release of somatostatin.

{OUT}
• [🟠 Paracrine brake] Through somatostatin (SSTR2 receptors) they suppress glucagon secretion by the alpha cell.''',
'a_o3_gaba_fmd': f'''{D}
Gamma-aminobutyric acid (a paracrine neurotransmitter of the islet) and the fasting-mimicking diet (FMD). In preclinical models they trigger expression of the Ngn3 gene and the PAX4 switch (FMD is not used in children with T1D because of the risk of ketoacidosis).

{IN}
• [🧪 Experimental node] Regeneration studies of Node 3.

{OUT}
• [🟢 Activation] Stimulate the Ngn3 gene and the PAX4 switch in the alpha cell.''',
}
