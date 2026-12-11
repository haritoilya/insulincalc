# -*- coding: utf-8 -*-
# Английский перевод карточек (часть 2: ядро, орбиты 1–3, связи).
D, IN, OUT = '【DEFINITION AND ROLE】', '⬅️ INCOMING LINKS:', '➡️ OUTGOING LINKS:'
N2 = {
'c_beta': f'''{D}
The main endocrine cells of the islets of Langerhans (normally ~60–70% of islet mass). They synthesize and secrete insulin, C-peptide, amylin, GABA and zinc ions (Zn²⁺). When the molecular brake (DYRK1A) is released, they are capable of mitotic division (self-renewal).

⬅️ INCOMING LINKS (WHAT AFFECTS IT):
• [🔴 Attack] CD8+ killer T cells destroy beta cells during insulitis.
• [🔴 Death signal] The JAK-STAT pathway and the glucose sensor TXNIP trigger caspase apoptosis.
• [🟢 Recovery] Return of “dormant” cells from dedifferentiation at high TIR.
• [🟢 Proliferation] The cell cycle (NFAT / Cyclin D2) triggers division when DYRK1A is blocked.

➡️ OUTGOING LINKS (WHAT IT AFFECTS):
• [🟢 Secretion] Releases C-peptide (the main marker of how well the pool is preserved).
• [🟠 Paracrine brake] High local insulin + Zn²⁺ + GABA shut down glucagon release by the alpha cell.''',
'c_cpep': f'''{D}
A protein fragment of the proinsulin molecule, cleaved off in an equimolar (1:1) ratio when the body's own insulin is formed. The main laboratory indicator of the number of living, working beta cells.

{IN}
• [🟢 Secretion] Released by the beta cell in proportion to its functional activity.

{OUT}
• [📊 Diagnostics] Checked every 3–6 months, strictly against a background of normal/moderately elevated glucose (6–9 mmol/L), to assess how well Nodes 1 and 2 are protecting the pool.''',
'c_alpha': f'''{D}
Endocrine cells of the islet (~20–30% of its mass) that secrete glucagon. In T1D they lose paracrine control from beta cells, causing a glucagon surge right after a meal, yet they are also the main cellular reserve for reprogramming into beta cells (the ARX/PAX4 switch).

{IN}
• [🟠 Brake] Local insulin + Zn²⁺ + GABA from the beta cell and somatostatin from the delta cell.
• [🔴 Stimulus] The amino acid sensor (mTOR) triggers glucagon release in response to protein.
• [🟢 Reserve] The Ngn3 gene and the PAX4 switch reprogram alpha cells into beta cells.

{OUT}
• [🔴 Pathology] A postprandial glucagon surge to the liver (GCGR) that raises blood sugar.''',
'a_o1_sstr2': f'''{D}
Somatostatin receptor type 2 (SSTR2) and insulin/zinc receptors on the alpha-cell membrane. Normally they close ion channels and block glucagon release in response to signals from beta and delta cells.

{IN}
• [🟠 Modulation] Pramlintide (mimics the amylin brake) and SSTR2 antagonists (ZT-01 — temporarily release the excess block during hypoglycemia).

{OUT}
• [🟠 Block] Shut down glucagon secretion by the alpha cell.''',
'a_o1_aasensor': f'''{D}
The intracellular sensor complex of the alpha cell (mTORC1 pathway) that responds to a rise in blood amino acids (arginine, alanine, glutamine) after a protein meal.

{IN}
• [🟠 Control] Meal order (Food Sequencing), fractional FPU counting and Zinc smooth out the sharp amino acid peak.

{OUT}
• [🔴 Stimulus] When local insulin is deficient, triggers a delayed glucagon release by the alpha cell.''',
'a_o2_ngn3': f'''{D}
Key transcription factors: Ngn3 (Neurogenin-3) starts the formation of new endocrine cells from ductal progenitors, while PAX4 suppresses the ARX gene and switches the alpha-cell profile into an insulin-producing, beta-like cell.

{IN}
• [🟢 Stimulation] GABA and the FMD metabolic protocol (in preclinical models).

{OUT}
• [🟢 Transdifferentiation] Turn alpha cells into new insulin-producing cells.''',
'a_o2_glucagon': f'''{D}
An alpha-cell hormone that binds GCGR receptors in the liver and triggers glycogen breakdown and the synthesis of new glucose (gluconeogenesis). In T1D it is released inappropriately right after a meal, worsening hyperglycemia.

{IN}
• [🔴 Secretion] Excess release by the alpha cell.
• [🟠 Block] Volagidemab (a GCGR blocker) and Berberine (an AMPK activator).

{OUT}
• [🔴 Glucotoxicity] Pushes sugar into the blood and activates the TXNIP protein in the beta cell.''',
'a_o2_vaso_cort': f'''{D}
Counter-insulin stress and water-balance hormones: vasopressin is released with dehydration and rising plasma osmolarity, while cortisol gives a circadian morning peak (the “dawn phenomenon”), boosting liver glucose output.

{IN}
• [🔴 Provocation] Cold water (<15 °C), dehydration and lack of sleep.
• [🟠 Suppression] Room-temperature water (20–25 °C) and Magnesium.

{OUT}
• [🔴 Load] Raise blood glucose and switch on the TXNIP cascade in the beta cell.''',
'a_o3_sstr2_pram': f'''{D}
Two targeted regulators of alpha cells: Pramlintide (a synthetic amylin analogue that slows the GI tract and suppresses glucagon after meals) and selective SSTR2 antagonists (ZT-01, which release the excess somatostatin brake when glucose falls below 3.9 mmol/L).

{IN}
• [💊 Node 4 pharmacology] Bihormonal correction of T1D.

{OUT}
• [🟠 Modulation] Control SSTR2 receptors and alpha-cell secretion.''',
'a_o3_volag_berb': f'''{D}
Volagidemab is a monoclonal antibody that blocks glucagon receptors (GCGR) in the liver; Berberine is a plant alkaloid that activates the AMPK enzyme and slows hepatic gluconeogenesis (in children on insulin it requires caution because of the risk of delayed hypoglycemia).

{IN}
• [💊 Node 4 levers] Control of the hepatic glucagon link.

{OUT}
• [🟠 Block] Block the action of glucagon on the liver (GCGR).''',
'a_o3_food_zn': f'''{D}
The nutrition protocol of Node 4: eating in a strict sequence “Fiber → Protein/Fat → Carbohydrates”, fractional counting of fat-protein units (FPU, < 25–30 g protein at a time), plus Zinc (insulin crystallization and the paracrine brake on alpha cells + GI mucosal protection in the form of L-carnosine) and Selenium (a cofactor of glutathione peroxidase).

{IN}
• [🥗 Daily protocol] Nutritional support.

{OUT}
• [🟠 Smoothing] Reduce peak stimulation of the amino acid sensor (mTOR) of the alpha cell.''',
'b_o1_erstress': f'''{D}
Endoplasmic reticulum stress — an overload of the “protein assembly factory” inside the beta cell. It leads to misfolding of proinsulin and the formation of hybrid insulin peptides (HIPs), which the immune system takes for foreign antigens.

{IN}
• [🟠 Protection] The chemical chaperones TUDCA and UDCA, and Imatinib, restore protein assembly.
• [🔴 Risk] Pancramin (non-specific stimulation of the pancreas during active insulitis).

{OUT}
• [🔴 Dormancy and attack] Pushes beta cells into “dormancy” (dedifferentiation) and delivers HIPs to the HLA Class I display.''',
'b_o1_txnip': f'''{D}
The main intracellular glucose sensor: with sugar spikes, expression of the TXNIP protein rises sharply, and it binds and blocks the mitochondrial antioxidant thioredoxin, causing an oxidative burst and the start of caspases (programmed death of the beta cell).

{IN}
• [🔴 Activation] Hyperglycemia, glucagon release from the liver, Vasopressin/Cortisol.
• [🟠 Blockade] Verapamil, the Mitochondrial Shield (Taurine, NAC, Glutathione, ALA, CoQ10, PQQ, Hypoxen) and high TIR.

{OUT}
• [🔴 Death] Triggers caspase apoptosis of the beta cell.''',
'b_o1_cellcycle': f'''{D}
The intranuclear mechanism of division (proliferation) of a mature beta cell. Normally the DYRK1A enzyme keeps NFAT transcription factors out of the nucleus, blocking replication. When the DYRK1A brake is released, NFAT factors enter the nucleus and switch on Cyclin D2 and CDK4, moving the beta cell from rest (G0) into mitosis (S/M).

{IN}
• [🟢 Conditions and stimuli] Endogenous growth factors (IGF-1, prolactin, serotonin, insulin), high TIR > 70–80%, and synergy of DYRK1A inhibitors (Harmine) + GLP-1.

{OUT}
• [🟢 Self-renewal] Triggers direct mitotic division of the beta cell (+500–700% in synergy).''',
'b_o2_zonulin': f'''{D}
The pathological cascade of the “Gut — Pancreas” axis: bile stasis (a GGT marker) and small intestinal bacterial overgrowth (SIBO) raise the protein zonulin, which opens the tight junctions of the mucosa. Bacterial lipopolysaccharides (LPS) enter the bloodstream and the pancreatic lymph nodes.

{IN}
• [🟠 Blockade] Choleretics (Hofitol, UDCA, Choline), LPS sorbents (Zosterin 60%, Enterosan, Bactistatin, Humic acids) and butyrate.

{OUT}
• [🔴 Provocation] The LPS flow activates dendritic cells and CD8+ killer T cells.''',
'b_o2_vagus': f'''{D}
The main parasympathetic nerve of the body, implementing the cholinergic anti-inflammatory reflex: by releasing acetylcholine it suppresses the release of pro-inflammatory TNF-α by macrophages and relaxes the sphincter of Oddi.

{IN}
• [🟢 Activation] Warm water in the morning (40–50 °C) and Choline (a precursor of acetylcholine).

{OUT}
• [🟠 Brake] Suppresses systemic pro-inflammatory cytokines (TNF-α).''',
'b_o2_myokines': f'''{D}
The systemic metabolic and oxygen background: myokines (muscle IL-6 and irisin, released during aerobic sport) raise insulin sensitivity and stimulate anti-inflammatory IL-10; Ferritin ensures O₂ transport to mitochondria, while hs-CRP (< 1.0 mg/L) and Homocysteine (< 6–7 µmol/L) control background inflammation.

{IN}
• [🟢 Support] Regular football, Hema-Plex (chelated iron), Magnesium and Panangin.

{OUT}
• [🟢 Modulation] Stimulate IL-10 and the work of Treg cells.''',
'b_o2_tir': f'''{D}
Time in Range — the percentage of the day when blood glucose is within the target corridor of 3.9–10.0 mmol/L (and glycated hemoglobin HbA1c < 6.5–7.0%). The main metabolic criterion for relieving glucotoxicity from the surviving beta cells.

{IN}
• [🟢 Achievement] Precise insulin therapy, a diet with glycemic-index control, Inositol and Chromium.

{OUT}
• [🟠 Protection] Blocks the switching on of the apoptosis sensor TXNIP.
• [🟢 Condition for division] Releases the cell-cycle block, allowing the beta cell to divide.''',
'b_o2_growth_factors': f'''{D}
The body's own hormonal and paracrine factors that stimulate beta-cell proliferation: autocrine insulin (via the IRS2 / PI3K / Akt pathway), insulin-like growth factor-1 (IGF-1), growth hormone (especially active in adolescence), prolactin/lactogens and local serotonin.

{IN}
• [🧬 Physiology] The natural hormonal growth background of a child with good sleep and nutrition.

{OUT}
• [🟢 Stimulation] Activate NFAT factors and Cyclin D2 in the cell cycle of the beta cell.''',
'b_o3_tudca': f'''{D}
Protectors of the endoplasmic reticulum: TUDCA (tauroursodeoxycholic acid) and UDCA (ursodeoxycholic acid) work as chemical chaperones, helping the beta cell fold proinsulin correctly and lowering bile viscosity (GGT); Imatinib (a c-Abl inhibitor) slows ER stress and dedifferentiation.

{IN}
• [💊 Node 2 protection] Protection of the intracellular insulin factory.

{OUT}
• [🟠 Stress relief] Suppress ER stress and the formation of defective hybrid peptides (HIPs).''',
'b_o3_pankramin': '''【DEFINITION AND ROLE — RISK ZONE】
A complex of regulatory polypeptides from bovine pancreatic tissue (a supplement with no evidence base in pediatric T1D). Unlike replacement enzymes (Creon), it tries to stimulate the cells of the pancreas itself non-specifically and carries protein fragments of an animal gland.

⬅️ INCOMING LINKS:
• [⚠️ External supplement] Requires caution during active insulitis.

➡️ OUTGOING LINKS:
• [🔴 RISK] May increase the metabolic load, the ER stress of beta cells and cross-antigenic noise.''',
'b_o3_water': '''【DEFINITION AND ROLE】
A fundamental physiological protocol:
1) In the morning on an empty stomach, 250–350 mL of warm water (40–50 °C) — activates the N. vagus, relaxes the sphincter of Oddi and starts bile outflow.
2) During the day and when blood glucose > 10 mmol/L — room-temperature water (20–25 °C, 30–35 mL/kg) — lowers osmolarity, restrains vasopressin and keeps TXNIP from switching on.
3) Avoiding cold water (< 15 °C) — prevents pyloric spasm and a cortisol release.

➡️ OUTGOING LINKS:
• [🟢 Activation] Switches on the anti-inflammatory N. vagus and lowers osmotic stress.''',
'b_o3_sport_hema': f'''{D}
A synergy of physical activity and electrolyte-oxygen support: regular football (release of the muscle myokines IL-6 and irisin), Hema-Plex (chelated iron with cofactors to replenish ferritin and remove tissue hypoxia during sport), Magnesium (citrate/glycinate — sleep and lower cortisol) and Panangin (intracellular K⁺ and Mg²⁺).

{OUT}
• [🟢 Systemic background] Stimulate myokines, IL-10 and the oxygen supply of mitochondria.''',
'b_o3_diet_chrom': f'''{D}
Metabolic unloading of beta cells: a low-glycemic-index (GI) diet, Myo-inositol (a second messenger of the insulin receptor) and Chromium (a cofactor of chromodulin). They raise tissue sensitivity to insulin and smooth out glucose peaks.

{OUT}
• [🟢 Result] Ensure a high TIR > 70–80% and relieve glucotoxicity.''',
'b_o3_mito_shield': f'''{D}
Comprehensive antioxidant and bioenergetic protection of the beta-cell mitochondria:
• Taurine, NAC (N-acetylcysteine), Glutathione and Octolipen (alpha-lipoic acid) — replenish the glutathione reserve and protect the thioredoxin protein.
• Coenzyme Q10, PQQ (pyrroloquinoline quinone) and Hypoxen — support the respiratory chain of ATP synthesis and mitochondrial biogenesis, and protect against hypoxia during sport.

{OUT}
• [🟠 Death blockade] Quench free radicals (ROS) and interrupt the TXNIP → Apoptosis cascade.''',
'b_o3_verapamil': f'''{D}
A slow L-type calcium channel blocker. In the randomized pediatric CLVer trial (JAMA) it was shown to preserve C-peptide secretion in children with newly diagnosed T1D by reducing intracellular calcium overload and suppressing expression of the TXNIP gene by 50–80%.

{OUT}
• [🟠 Direct block] Suppresses the glucose sensor TXNIP and protects the beta cell from apoptosis.''',
'b_o3_regen_beta': f'''{D}
Technologies for restoring beta-cell mass (Node 3):
1) DYRK1A inhibitors (Harmine and analogues) in combination with GLP-1 receptor agonists — release the intranuclear ban on division and, in synergy, speed up the replication of human beta cells 5–7 times (+700%).
2) Hypoimmune iPSC stem cells (CRISPR / CD47, VX-264 / Sana projects) — replacing the lost pool without lifelong immunosuppression.

{OUT}
• [🟢 Replication] Activate the cell cycle (NFAT / Cyclin D2) and replenish the beta-cell pool.''',
'e_core_1': '''【PARACRINE BRAKE IN THE CORE】
From: Beta cell ──► To: Alpha cell
Mechanism: A high local concentration of insulin, zinc ions (Zn²⁺) and GABA from the secretory granules of beta cells closes the potassium channels of alpha cells and stops glucagon release.''',
'e_core_2': '''【SOMATOSTATIN BRAKE IN THE CORE】
From: Delta cell ──► To: Alpha cell
Mechanism: Somatostatin released by the delta cell binds SSTR2 receptors of the alpha cell and suppresses excess glucagon secretion.''',
'e_core_3': '''【BETA-CELL REDIFFERENTIATION】
From: “Dormant” beta cells ──► To: Beta cell
Mechanism: When sugar stabilizes (TIR > 70–80%) and ER stress is relieved, dormant cells switch the PDX1 and MAFA genes back on and return to insulin synthesis.''',
'e_core_4': '''【FUNCTIONAL POOL MARKER】
From: Beta cell ──► To: C-peptide
Mechanism: For every molecule of its own insulin, the beta cell releases 1 molecule of C-peptide into the blood.''',
'e_d1': '''【INCRETIN STIMULATION OF THE DELTA CELL】
From: GLP-1 and GIP receptors ──► To: Delta cell
Mechanism: Activation of the cAMP/PKA pathway stimulates somatostatin secretion, which then brakes the alpha cell.''',
'e_a5': '''【GLUCAGON'S CROSS-LOBE HIT ON THE BETA CELL】
From: Glucagon ──► Liver (GCGR) ──► To: TXNIP sensor (Beta cell)
Mechanism: An inappropriate glucagon surge after a meal makes the liver release extra glucose, which raises blood sugar and switches on the apoptosis gene TXNIP in beta cells.''',
'e_b5': '''【MITOTIC DIVISION OF THE BETA CELL】
From: Cell cycle (DYRK1A ⊣ NFAT / Cyclin D2) ──► To: Beta cell
Mechanism: When the DYRK1A brake is released and growth factors (IGF-1, GLP-1, insulin) are present against a background of high TIR, direct division (replication) of the body's own beta cells is triggered.''',
'e_b17': '''【THYMUSAMIN RISK VECTOR】
From: Thymusamin ──► To: CD8+ killer T cells
Mechanism: Non-specific peptide stimulation of the thymus can activate both protective Treg cells and autoreactive CD8+ killer T cells at the same time, intensifying insulitis.''',
'e_b25': '''【PANCRAMIN RISK VECTOR】
From: Pancramin ──► To: ER stress and HIPs
Mechanism: Forced peptide stimulation of pancreatic tissue during active autoimmune inflammation can increase the metabolic overload (ER stress) and create cross-antigenic noise.''',
'e_b31': '''【START OF BETA-CELL DIVISION】
From: DYRK1A inhibitors (Harmine) + GLP-1 ──► To: Cell cycle (NFAT / Cyclin D2)
Mechanism: Releasing the intranuclear DYRK1A brake, in synergy with activation of the cAMP/PKA pathway, speeds up the division of human beta cells 5–7 times.''',
}
