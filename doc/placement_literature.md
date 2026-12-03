# Where each protein sits: literature vs model (3 Dec 2026)

Literature check of experimental localization in CA1 pyramidal spines and dendrites, with Purkinje cells
for contrast. Sources were checked against PubMed/PMC records. Most were read as abstracts only; full
text was read for Lőrincz 2007, Burette 2010, Hoogland & Saggau 2004, Korkotian 2016 and the Basnayake
papers. "UNVERIFIED" marks claims seen only second-hand. Model counts are seed 1 (see
`mcell_port_plan.md`, "Where everything is placed"). No model change has been made from this yet.

## Plasma membrane

| Protein | Literature (CA1 unless stated) | Quantitative | Model now | Verdict | Suggested |
|---|---|---|---|---|---|
| NMDAR | In virtually all spine synapses. An extrasynaptic NR2B pool sits on the shaft and spine sides. | Synaptic content CV ≈ 0.65 | 35 on PSD | OK | Keep |
| AMPAR | Synaptic, but absent from ~12% of synapses. Small extrasynaptic pool on spine and shaft. | Extrasynaptic ≈ 10–15% of synaptic density (from a thesis, not peer-reviewed) | 278 on PSD | OK | Keep (an optional ~10% extrasynaptic pool) |
| mGluR5 (mGluR1 absent from CA1 pyramidal cells) | Ring just outside the PSD, excluded from the PSD itself. Density falls with distance from the PSD. Also on dendritic shafts. | Only ~25% of mGluR5 is in the perisynaptic ring. The ~60 nm ring width is UNVERIFIED. | 1,345 on the spine outside the PSD, uniform; none on the shaft | **Change** | Ring next to the PSD, plus a lower uniform density on the rest of the head, the neck and the shaft |
| PLCβ1, Gαq/11 | Gq: membrane outside the synapse on spines, dendrites and soma, almost excluded from the PSD. PLCβ1: concentrated just around the PSD, also on smooth ER and the PM. | Qualitative only | All membrane outside the PSD, uniform | Mostly OK | Keep (optionally enriched around the PSD) |
| VSCC | Spine entry is mostly R-type (Cav2.3, which sits on spines). About half the bAP Ca²⁺ signal is R/T-type in both spines and dendrites; L-type is ~10–17%. | **1–20 per spine, increasing with spine volume** (~5 is typical, but that comes from a commentary). No spine/shaft ratio found. | 0.975/µm² on all membrane; seed 1 has 0 on the spine, 14 on the shaft | **Too few on the spine** | A fixed spine count (~5, scaled with head volume) plus the shaft density |
| Orai1 | Puncta in a subset of spines (cultured neurons). Pairs with STIM2. Amplifies NMDAR-evoked spine Ca²⁺. | 40–63% of spines carry puncta. No head, neck or EM data. | 21 at random: 3 head, 3 neck, 15 shaft | Uncertain | Random is defensible; or cluster in the spine head |
| PMCA (PMCA2w) | **Concentrated at the PSD**, extending ≤100 nm beyond its edge. Some on the rest of the spine; sparse in dendrites. | 78% of puncta overlap glutamatergic synapses. No absolute densities. | 998/µm² uniform on head (including PSD), neck and shaft | **Change** | Enrich at and around the PSD; lower shaft density |
| NCX1 | **Mainly on the dendritic shaft.** Rare on spines: 90% head, 10% neck, outside the PSD. | **Shaft:spine density ≈ 7.5:1** (8.75 in stratum radiatum) | 142/µm² uniform | **Change** | Shaft density ~7.5× spine density, spine copies outside the PSD |

Sources: Racca 2000 J Neurosci (PMID 10729331); Andrásfalvy & Magee 2001 J Neurosci (PMID 11717348);
Luján 1996 Eur J Neurosci (PMID 8758956); Luján 1997 J Chem Neuroanat (PMID 9412905); Tanaka 2000 Eur J
Neurosci (PMID 10762307); Fukaya 2008 Eur J Neurosci (PMID 18973591); Sabatini & Svoboda 2000 Nature
(doi:10.1038/35046076); Yasuda 2003 Nat Neurosci (PMID 12937422); Bloodgood & Sabatini 2007 Neuron (PMID
17224406); Hoogland & Saggau 2004 J Neurosci (doi:10.1523/JNEUROSCI.1677-04.2004); Parajuli 2012 J
Neurosci (PMID 23015445); Korkotian 2017 J Physiol (PMID 27393042); Maneshi 2020 Cell Rep (PMID 33264616);
Burette 2010 Neuroscience (PMID 20678993); Lőrincz 2007 PNAS (PMID 17215351).

## ER

| Protein | CA1 / hippocampus | Purkinje | Model now | Verdict | Suggested |
|---|---|---|---|---|---|
| RyR | In spines and in shafts near spines (hippocampal EM, subfield not stated). Light microscopy (STED): **at the base of the SA and the bottom of the spine neck, not in the head**, more often in synaptopodin-positive spines. CA1 overall is relatively RyR-low. Isoform unclear (RyR1 vs RyR2/3, UNVERIFIED). | Dendritic shafts, **not spines** | Uniform: 8 head SA, 13 neck SA, 11 SA base, 86 dendritic ER | Change (kept uniform for now by decision) | Move head-SA RyR to the neck and base |
| IP3R1 | **Mainly in dendritic shafts and soma**, clustered at branch points. Functional IP3R-dependent release still occurs in ER-containing CA1 spines (blocked by heparin). | **In every spine** and in shafts | Uniform: 6 head SA, 9 neck SA, 3 base, 49 dendritic ER | Uncertain (kept uniform for now) | Bias toward the shaft; keep a few in the SA |
| SERCA | SERCA3 sits in the spine head above the SA (STED). No CA1 data on SERCA2b in the SA vs shaft. | Widespread in ER | 1,000/µm² uniform | OK / uncertain | Keep (optionally a denser head SA) |
| STIM | **STIM2** is the main neuronal STIM, present in almost all mushroom spines. STIM1 is mostly somatic. No head-vs-neck mapping. | – | Implicit (Orai reads ER Ca at the nearest SA point) | OK | If made explicit: STIM2 on the head/neck SA |
| SA occupancy | 82% of CA1 mushroom spines have an SA. It spans head and neck in 57%, head only in 11%, neck only in 14%. | Smooth ER enters spines | SA spans head, neck and base | OK | Keep |

**RyR/IP3R reversal: confirmed for the spine compartment.** In Purkinje cells, spines contain IP3R and
RyR stays in the shaft (Walton 1991; Satoh 1990). In hippocampal neurons the pattern is reversed: RyR is
in spines (neck/base of the SA) and IP3R is mostly in shafts (Sharp 1993; Vlachos 2009; Basnayake 2019).
Caveats: Sharp's hippocampal EM does not name the subfield, and CA1 spines with ER still show functional
IP3R release (Holbro 2009).

Sources: Sharp 1993 J Neurosci (PMID 8392539); Walton 1991 J Cell Biol (PMID 1645737); Satoh 1990 J Cell
Biol (doi:10.1083/jcb.111.2.615); Vlachos 2009 J Neurosci (PMID 19176811); Basnayake 2019 PLoS Biol
(PMC6548358); Basnayake 2021 Sci Adv (PMID 34524854); Hertle & Yeckel 2007 Neuroscience (PMID 17981403);
Holbro 2009 PNAS (PMC2736455); Takei 1992 J Neurosci (PMID 1311032); Sun 2014 Neuron (PMID 24698269);
Garcia-Alvarez 2015 Mol Biol Cell (PMC4357513); Korkotian 2017; Spacek & Harris 1997 J Neurosci
(PMC6793680); Chirillo 2019 Sci Rep (doi:10.1038/s41598-019-40520-x).
