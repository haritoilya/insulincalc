# -*- coding: utf-8 -*-
# Английский перевод изменений версии 1.5 (кольцо цикла Кребса, сокращённые карточки).
# Применяется поверх прежнего перевода скриптом tools/build_t1d_data.py
D = '【DEFINITION AND ROLE】'
IM = '【DEFINITION AND ROLE — IMMUNOMETABOLISM】'
KC = '【DEFINITION AND ROLE — KREBS CYCLE】'
IN, OUT = '⬅️ INCOMING LINKS:', '➡️ OUTGOING LINKS:'
L = {
'lbl_krebs_ring': '⚡ KREBS CYCLE RING: ATP/ADP · α-KG · SUCCINATE · ITACONATE',
'lbl_lobe_beta': 'LOBE 1: BETA CELL (PROTECTION, IMMUNITY, MITOCHONDRIA/TCA, DIVISION AND GUT)',
'ring_lbl_3': 'ORBIT 3 (OUTER): DRUGS, BIOTECH, TCA COFACTORS, SPORT AND WATER',
'ring_lbl_1': 'ORBIT 1: INTRACELLULAR PATHWAYS AND TCA METABOLITES',
'legend_box': '💡 v4: KREBS CYCLE RING (⚡) AND TCA COFACTORS ADDED   |   HOVER OR TAP A CELL FOR THE FULL CARD   |   🔴 Attack/Risk   |   🟠 Block/Brake   |   🟢 Protection/Division',
'k_o1_akg': '<b>α-Ketoglutarate (α-KG)</b><br><i>(TCA metabolite · PDX1/MAFA · GABA)</i><br>Protects beta-cell identity',
'k_o1_succinate': '<b>Succinate (SUCNR1)</b><br><i>(Broken TCA · HIF-1α · IL-1β)</i><br>The “alarm metabolite” (CD8+)',
'k_o1_itaconate': '<b>Itaconate (from citrate)</b><br><i>(Brake on inflammation and ROS)</i><br>The macrophages’ endogenous shield',
'b_o2_cd8': '<b>CD8+ killer T cells (Insulitis)</b><br><i>(Warburg glycolysis · Succinate)</i><br>The main executors of the attack',
'b_o2_treg': '<b>Treg cells (and IL-10)</b><br><i>(Depend on a healthy TCA and butyrate)</i><br>Brake on autoaggression',
'b_o2_butyrate': '<b>SCFAs: Butyrate and C2–C4 acids</b><br><i>(TCA fuel of colonocytes and Treg)</i><br>Seals the tight junctions',
'k_o3_cofactors': '<b>⚡ TCA cofactors: B1, B2, B3, B5 + L-carnitine + Iron / Copper</b><br><i>(Pyruvate entry · FAD/NAD+ electron transfer · fatty-acid shuttle)</i><br>Protects the Krebs-cycle “engine” from lactate acidification and ROS leakage',
'e_k1': 'PDX1/MAFA',
'e_k2': 'IL-1β / CD8+',
'e_k3': 'succinate brake',
'e_k4': 'fuels TCA and α-KG',
'v1_subtitle': 'Planetary model · Scientific Universe v1.5',
'v1_crossings': '<b>Reading the arrows</b><br>Solid green — protection, stimulation, division or regeneration. Solid pink-red — attack, pathology or risk. Dashed amber with a cross-bar — blocking or braking.<br>Solid orange — a link to the Krebs cycle. A bridge arc marks a crossing with no connection. The arrowhead shows the direction of the link.',
}
N = {
'ring_krebs': '''【KREBS CYCLE RING (TCA / ATP-ADP)】
The central metabolic switchboard, running through all 3 lobes of the islet (Beta, Alpha, Delta) and linking them to immunometabolism.

• In the Beta cell: the only sugar sensor (a rise in ATP/ADP → insulin release). Under overload — ROS leakage → TXNIP → apoptosis.
• In the Alpha cell: burns amino acids (via α-KG / mTOR) and hands substrates to the liver for gluconeogenesis.
• In the Delta cell: supplies ATP for somatostatin release (boosted by the GLP-1 / cAMP pathway).
• In Immunity: a healthy TCA grows protective Treg (from butyrate), while a broken TCA with succinate feeds aggressive CD8+ cells.''',
'lbl_krebs_ring': '''【THE ENERGY CIRCUIT OF THE ISLET AND IMMUNITY】
Unites the metabolism of glucose, amino acids and fatty acids (butyrate) in all three islet cells and in the immune system.''',
'c_beta': f'''{D}
The main endocrine cells of the islets of Langerhans (~60–70% of islet mass). They synthesize and secrete insulin, C-peptide, amylin, GABA and zinc ions (Zn²⁺). The only sugar sensor — burning glucose in the Krebs cycle (a rise in ATP/ADP).

{IN}
• [🔴 Attack] CD8+ killer T cells destroy beta cells during insulitis.
• [🔴 Death signal] The JAK-STAT pathway and the glucose sensor TXNIP trigger apoptosis.
• [🟢 Recovery] Return of “dormant” cells at high TIR and with α-ketoglutarate (α-KG).
• [🟢 Proliferation] The cell cycle (NFAT / Cyclin D2) when DYRK1A is blocked.

{OUT}
• [🟢 Secretion] Releases C-peptide.
• [🟠 Paracrine brake] Insulin + Zn²⁺ + GABA shut down glucagon release by the alpha cell.''',
'c_dediff': f'''{D}
Dedifferentiated beta cells: a protective transition into a “dormant” state with the insulin-synthesis genes (PDX1, MAFA) switched off.

{IN}
• [🔴 Stress] ER stress and a failure of the Krebs cycle (a drop in α-ketoglutarate).

{OUT}
• [🟢 Redifferentiation] With high TIR > 70–80% and enough α-KG they return to work.''',
'c_cpep': f'''{D}
A proinsulin fragment cleaved off 1:1 when the body's own insulin is made. The main marker of the number of living beta cells.

{IN}
• [🟢 Secretion] Released by the beta cell when ATP/ADP rises in the Krebs cycle.''',
'c_delta': f'''{D}
Endocrine cells of the islet (~5–10%) that secrete somatostatin. They use ATP from the Krebs cycle to release somatostatin.

{IN}
• [🟢 Stimulation] GLP-1 and GIP receptors (cAMP/PKA) boost the TCA enzymes and somatostatin release.

{OUT}
• [🟠 Paracrine brake] Through SSTR2 they suppress glucagon secretion by the alpha cell.''',
'c_alpha': f'''{D}
Endocrine cells of the islet (~20–30%) that secrete glucagon. Sensitive to amino acids through their burning in the Krebs cycle (α-KG / mTOR). The main reserve for transdifferentiation into beta cells.

{IN}
• [🟠 Brake] Insulin + Zn²⁺ + GABA and somatostatin.
• [🔴 Stimulus] The amino acid sensor (mTOR).
• [🟢 Reserve] The Ngn3 gene and the PAX4 switch.

{OUT}
• [🔴 Pathology] A postprandial glucagon surge to the liver (GCGR).''',
'k_o1_akg': f'''{KC}
The key protective metabolite of the Krebs cycle. It works as a cofactor of demethylase enzymes that hold the beta-cell identity genes (PDX1 / MAFA), takes part in GABA synthesis (the brake on the alpha cell) and links amino acid metabolism to the mTOR pathway.

{IN}
• [🟢 TCA ring] Synthesized when the Krebs cycle works fully (with the help of Octolipen/ALA and B vitamins).

{OUT}
• [🟢 Protection] Prevents beta cells from going into “dormancy” (dedifferentiation) and supports the energy for division.''',
'k_o1_succinate': f'''{IM}
An intermediate of the Krebs cycle that accumulates when the TCA breaks (the Warburg effect in aggressive CD8+ killer T cells and pro-inflammatory macrophages). Through the SUCNR1 receptor it activates the HIF-1α factor and fuels the release of IL-1β.

{IN}
• [🔴 Overload] A break in the TCA in immune cells during inflammation and a shortage of O₂/cofactors.
• [🟠 Suppression] Endogenous Itaconate and a clean TCA (butyrate + L-carnitine).

{OUT}
• [🔴 Inflammation] Drives the cytokine storm (IL-1β) and the aggression of CD8+ killer T cells.''',
'k_o1_itaconate': f'''{IM}
An anti-inflammatory metabolite synthesized from Krebs-cycle citrate in macrophages. It inhibits succinate dehydrogenase, lowers the accumulation of succinate and activates the antioxidant Nrf2 pathway.

{IN}
• [🟢 TCA ring] Formed with a normal flow of citrate into the mitochondria.

{OUT}
• [🟠 Block] Quenches the accumulation of Succinate and restrains pro-inflammatory cytokines (IL-1β).''',
'd_o1_glp1r': f'''{D}
Membrane incretin receptors on delta cells. They activate the cAMP/PKA pathway, which boosts the enzymes of the Krebs cycle and stimulates the release of somatostatin.

{IN}
• [🟢 Endogenous signal] The gut's own GLP-1.
• [🟢 Pharmacology] GLP-1 receptor agonists and Tirzepatide.

{OUT}
• [🟢 Activation] Trigger somatostatin secretion by the delta cell.''',
'd_o2_incretin': f'''{D}
Glucagon-like peptide-1, produced by L cells of the gut in response to fiber and meal order.

{OUT}
• [🟢 Signal] Binds GLP-1/GIP receptors on delta and beta cells.''',
'd_o3_glp1_drugs': f'''{D}
GLP-1 receptor agonists and dual GIP/GLP-1 agonists. They suppress postprandial glucagon via delta cells, reduce ER stress and speed up beta-cell division in synergy with DYRK1A inhibitors.''',
'd_o3_fiber': f'''{D}
Dietary fiber (vegetables, greens, cooled potatoes/grains, inulin) that the microbiota ferments into butyrate and that stimulates the L cells of the gut.''',
'a_o1_sstr2': f'''{D}
Somatostatin (SSTR2) and insulin/zinc receptors on the alpha cell. They block glucagon secretion.''',
'a_o1_aasensor': f'''{D}
The alpha-cell sensor (mTORC1 pathway) that responds to amino acids (arginine, alanine, glutamine) through their burning in the Krebs cycle (α-KG).''',
'a_o2_ngn3': f'''{D}
Transcription factors: Ngn3 starts neogenesis, while PAX4 suppresses ARX and switches the alpha cell into a beta-like one.''',
'a_o2_glucagon': f'''{D}
An alpha-cell hormone; it triggers gluconeogenesis in the liver (drawing oxaloacetate and malate out of the Krebs cycle) and raises blood sugar.''',
'a_o2_vaso_cort': f'''{D}
Hormones of dehydration and stress that increase hepatic gluconeogenesis and the TXNIP load on the beta cell.''',
'a_o3_gaba_fmd': f'''{D}
GABA (a paracrine signal linked to α-ketoglutarate) and FMD (in preclinical models) stimulate PAX4 and Ngn3.''',
'a_o3_sstr2_pram': f'''{D}
Targeted regulators of alpha cells: Pramlintide (suppresses glucagon after meals) and ZT-01 (restores the response to hypoglycemia).''',
'a_o3_volag_berb': f'''{D}
Volagidemab blocks GCGR in the liver; Berberine activates AMPK and lowers liver glucose output.''',
'a_o3_food_zn': f'''{D}
The nutrition protocol of Node 4: meal order, fractional FPU counting, Zinc and Selenium.''',
'b_o1_hlai': f'''{D}
Major histocompatibility complex class I proteins on the beta-cell surface.''',
'b_o1_jakstat': f'''{D}
An intracellular signaling cascade that carries the signal from IFN-γ to the nucleus of the beta cell.''',
'b_o1_erstress': f'''{D}
An overload of the proinsulin assembly factory with the formation of hybrid insulin peptides (HIPs).''',
'b_o1_txnip': f'''{D}
With Krebs-cycle overload and ROS leakage, thioredoxin is oxidized, TXNIP is activated and caspase apoptosis of the beta cell is triggered.''',
'b_o1_cellcycle': f'''{D}
The mechanism of mitotic division of the beta cell. It needs a large ATP expenditure from a healthy Krebs cycle and the release of the DYRK1A brake.''',
'b_o2_cd8': f'''{IM}
Cytotoxic T lymphocytes. They run on “fast dirty fuel” (aerobic glycolysis / the Warburg effect) with a broken Krebs cycle and an accumulation of succinate.''',
'b_o2_treg': f'''{IM}
Regulatory T lymphocytes. They depend entirely on a complete, healthy Krebs cycle and on fatty-acid oxidation (above all of butyrate from the gut).''',
'b_o2_autoab': f'''{D}
Specific antibodies of B lymphocytes against beta-cell proteins.''',
'b_o2_cytokines': f'''{D}
Pro-inflammatory cytokines; they are amplified by succinate and activate JAK-STAT.''',
'b_o2_butyrate': f'''{D}
Butyric and other short-chain fatty acids — direct fuel for the Krebs cycle in gut cells and in protective Treg cells.''',
'b_o2_zonulin': f'''{D}
Intestinal permeability and the flow of bacterial LPS endotoxins to the pancreas.''',
'b_o2_vagus': f'''{D}
The main parasympathetic nerve, implementing the anti-inflammatory reflex.''',
'b_o2_myokines': f'''{D}
The systemic background and the oxygen supply of the respiratory chain and of aconitase, an enzyme of the Krebs cycle.''',
'b_o2_tir': f'''{D}
The percentage of time in the target range of 3.9–10.0 mmol/L; it relieves the pyruvate overload of the Krebs cycle.''',
'b_o2_growth_factors': f'''{D}
The body's own stimuli for beta-cell division (IGF-1, prolactin, serotonin, autocrine insulin).''',
'b_o3_teplizumab': f'''{D}
Depletes aggressive CD8+ killer T cells while preserving protective Treg cells.''',
'b_o3_thymusamin': '''【DEFINITION AND ROLE — RISK ZONE】
Non-specific stimulation of the whole T-cell arm (a risk of intensifying insulitis).''',
'b_o3_gad': f'''{D}
Shift the balance of the immune system toward Treg cells.''',
'b_o3_vitd': f'''{D}
Through VDR receptors it supports Treg cells and suppresses Th1/Th17.''',
'b_o3_ritux': f'''{D}
Temporarily depletes B lymphocytes and lowers autoantibody production.''',
'b_o3_baricitinib': f'''{D}
Block the JAK-STAT pathway and resolve inflammation.''',
'b_o3_gi_enzymes': f'''{D}
Compensate exocrine function and relieve spasm of the sphincter of Oddi.''',
'b_o3_gi_sorb': f'''{D}
Clean-up of the “Gut — Bile — Pancreas” axis, supply of butyrate and sorption of LPS.''',
'b_o3_tudca': f'''{D}
Relieve ER stress and the formation of hybrid HIPs peptides.''',
'b_o3_pankramin': '''【DEFINITION AND ROLE — RISK ZONE】
A risk of ER overload and antigenic noise during active insulitis.''',
'b_o3_water': f'''{D}
Warm water in the morning (40–50 °C), room-temperature water during the day (20–25 °C), no ice-cold water (<15 °C).''',
'b_o3_sport_hema': f'''{D}
Aerobic exercise, ferritin (iron for aconitase of the TCA), K⁺/Mg²⁺ electrolytes and sleep.''',
'b_o3_diet_chrom': f'''{D}
Raise insulin sensitivity and keep TIR high.''',
'k_o3_cofactors': '''【DEFINITION AND ROLE — KREBS CYCLE COFACTORS】
Essential helpers without which the Krebs cycle stalls and starts throwing off free-radical sparks (ROS):
• B1 (thiamine) and B5 — open the entry of pyruvate into the TCA (protection from lactate acidification).
• B2 (FAD) and B3 (NAD+) — electron carriers to the respiratory chain.
• L-carnitine — carries fatty acids into the mitochondria (critical for Treg cells and for muscles during football).
• Iron and Copper — the basis of the enzyme aconitase and of the cytochromes of the respiratory chain.

➡️ OUTGOING LINKS:
• [🟢 TCA launch] Support clean burning in the Krebs Cycle Ring (ATP/ADP, α-KG) and the growth of Treg.''',
'b_o3_mito_shield': f'''{D}
Antioxidant and bioenergetic protection of the mitochondria (Octolipen/ALA is a direct cofactor of pyruvate dehydrogenase and α-ketoglutarate dehydrogenase of the TCA).''',
'b_o3_verapamil': f'''{D}
Suppresses the TXNIP gene by 50–80% and preserves C-peptide (CLVer).''',
'b_o3_regen_beta': f'''{D}
Technologies for restoring beta-cell mass (Node 3).''',
}
