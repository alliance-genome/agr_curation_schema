# Expanded phenotype annotation proposal

Assessed December 4, 2026 against Alliance schema main `bd50dbff06e282ee743612e9f09ce5a524367d84`, the seven installed MOD source snapshots, the live read-only persistent store, and curator feedback. This is a proposed schema extension, not a statement that production loaders or curation forms implement it.

## Recommendation

Retain Gene, Allele and AGM phenotype annotations. Add separately identified perturbations, paper-scoped experiments, populations, quantitative observations and mapped QTLs. Give perturbations, experimental subjects and QTLs their own annotation subtypes. Keep measurements, scoped evidence, treatments, structured phenotype expressions and derivation provenance as owned details.

The annotation remains the unit of the biological assertion. A reference, qualifier, condition group, observation stage or source genotype can change its meaning. Do not deduplicate assertions solely by subject and phenotype term. Use provider-assigned stable internal IDs and preserve source keys separately; minting an Alliance ID must not change the source identity used for updates.

The seven MOD examples contain real source values. `preview-` identifiers are proposed internal keys for review, not existing public accessions. These are validation and mockup samples, not complete release loads. Production ingestion also requires identifier resolution, approved vocabulary terms, loader support and an agreed cleanup/ownership policy.

## Current model and persistent store

The current schema already has `GenePhenotypeAnnotation`, `AllelePhenotypeAnnotation`, `AGMPhenotypeAnnotation`, their DTOs and three ingest sets. It supports textual statements, phenotype terms, affected entities, a singular qualifier, conditions and references. Several details are optional or not enforced by the generated ingest schema. `evidence_curie` is a **Reference identifier**, not an ECO evidence code. This proposal adds explicit scoped `PhenotypeEvidence.evidence_codes` / `PhenotypeEvidenceDTO.evidence_code_curies`.

A December 4 read-only production query counted 1,775,518 active phenotype annotations: FB 187,195; MGI 403,074; RGD 467,546; SGD 305,997; WB 27,705; XB 5,242; ZFIN 378,759. There were 21 additional obsolete XB records. The inspected production phenotype table has a textual object and reference, but lacks the proposed structured context, measurement, sex, qualifier and negation fields. The query found 1,469,992 annotation-term links, 411,798 condition links and no annotation-note links. All inspected phenotype annotation primary_external_id and mod_internal_id values were null. Counts describe this deployed snapshot, not the completeness of MOD curation.

Consequently, schema support, source export coverage and deployed software support must be reviewed separately. This PR does not modify Java, production tables or data.

## Proposed structure

```mermaid
flowchart TD
  G[Gene / Allele / AGM] --> A[Existing phenotype annotation subtypes]
  P[PhenotypePerturbation] --> PA[PerturbationPhenotypeAnnotation]
  E[PhenotypeExperiment] --> EA[ExperimentPhenotypeAnnotation]
  L[QuantitativeTraitLocus] --> LA[LocusPhenotypeAnnotation]
  E --> P
  E --> POP[PhenotypePopulation]
  E --> Q[QuantitativePhenotypeObservation]
  Q --> M[PhenotypeMeasurement]
  A --> D[PhenotypeDescription: entity, quality, related entity]
  A --> EV[Scoped evidence / qualifiers / derivation]
  PA --> EV
  EA --> EV
  LA --> EV
```

A perturbation is an experimental subject, not the reagent material, target gene or background strain. A paper-scoped experiment describes context and can be the subject where no persistent biological entity is justified. A population describes an assessed cohort without manufacturing an AGM. A quantitative observation may stand alone; its link to a qualitative annotation is optional. A QTL is a mapped locus, not a claim about its causal gene or variant.

Perturbation and experiment subject slots follow the repository convention of distinct association subjects for types belonging to different data tables. The new perturbation/experiment subjects do not broaden `BiologicalEntity` to include experiments. The legacy biological subject is not required on perturbation/experiment subtypes; their new subtype-specific subjects are required. The QTL subtype instead narrows the inherited biological subject to QuantitativeTraitLocus, following the Gene/Allele/AGM pattern. This does not change the base class requiredness; physical table design remains an implementation decision.

## Source-to-model findings

| MOD | Source objects and observation grain | Proposed representation | Remaining limit |
|---|---|---|---|
| FlyBase | Chado `phenstatement`, `phenotype`, `phenotype_cvterm`, `phendesc`, genotype and environment | AGM assertion; plural FBcv qualifiers; separate FBdv timing; narrative assertions retained separately | Resolve exported AGM identity and insertion remapping; comparisons in `phenotype_comparison` belong to genetic interactions |
| MGI | `voc_annot` type 1002 with `voc_evidence`, properties and notes; derived types 1015, 1028, 1031 | Genotype-reference-MP assertion; scoped evidence, sex and center roles; derived gene/allele assertions retain source annotation and genotype links | Source annotation keys are not public stable IDs; obtain official ECO mappings and update contract |
| SGD | `phenotypeannotation`, `phenotypeannotation_cond.group_id`, APO terms, alleles and taxonomy background | One assertion and full experiment context per condition group; preserve assay, mutant, reporter and laboratory-strain data | Convert taxonomy background to real AGM identities; do not use internal taxonomy keys as NCBI taxon accessions |
| WormBase | WS298 `RNAi`, `Variation`, `Strain` phenotype tags and local `#Phenotype_info` | Split RNAi assertions by term while retaining perturbation, reagent, inferred targets, background and local evidence; ordinary variation/strain assertions remain Allele/AGM annotations | Confirm stable assertion IDs and remaining Quantity meanings; never assume a perturbation-level movie directly supports every phenotype |
| RGD | `full_annot`; PhenoMiner experiment, record, sample, measurement, condition and individual rows; `qtls`, markers and linked strains | Qualitative assertions; independent quantitative observations/cohorts; source QTL records and locus annotations | Reduced copy requires coverage caveats; no inferred qualitative links, causal allele or study cross direction |
| Xenbase | `cur_exp_experiment` (curxpx), `cur_exp_co_prop`, `cur_exp_pheno`, `cur_exp_stm_pheno`, `cur_exp_statement`, decomposition, treatment and assay conditions | Paper-scoped experimental subjects; separate application and observation stages; structured anatomical and expression phenotypes | Confirm statement reuse/identity, expression relation direction and ambiguous source status before production conversion |
| ZFIN | `phenotype_statement`, `phenotype_experiment`, fish experiment, conditions, stage, figure and generated mappings | Fish/AGM assertion, observation stage, source EQ/relational quality, normal/abnormal tag and direct figure evidence | Confirm compound entity relations and generated mapping/comparator semantics; ZDB-FISH is a fish/AGM identifier |

### FlyBase

The fresh samples include multiple FBcv terms on a single statement, rather than collapsing the qualifiers into one string. FBdv timing is kept separately. Source genotype names are not safe database identities: the sample dependency keys are explicitly provisional until the existing export mapping is applied. Controlled and narrative statements remain separate assertions; sharing a genotype does not prove one-to-one equivalence. The November 20 decision is retained: genetic interaction comparisons are not phenotype assertions on a fabricated starting genotype. Preserve starting/interacting/full genotypes and provenance in the interaction work rather than silently subtracting components.

### MGI

The sample preserves separate references for genotype MGI:6279204 and retains normal, female and male distinctions. The normal assertion is not negated. Center examples retain phenotyping center, interpretation center and resource roles independently. Source `NA` remains `source_sex_text`; it is not translated to pooled sexes. Six derived gene examples preserve `_SourceAnnot_key` and the resolved source genotype. Repeated gene/term projections with different supporting contexts must remain distinguishable. The source note type and multiple evidence-specific notes must be preserved by a complete exporter; this bounded sample does not cover every note category.

### SGD

Annotation 7786817 yields 21 separate chemical condition groups; these are 21 assertions, not one assertion with 21 alternative treatments. The sample also includes a temperature group and a record without conditions. The APO experiment and mutant terms remain different fields. `strain_name` is retained as laboratory text; source taxonomy background needs a real AGM mapping. Reporter and assay-specific properties remain part of the model even where the selected rows are null. Comments should use typed notes or explicit source properties without inventing condition semantics.

### WormBase

RNAi records are perturbation subjects, PCR products/other materials are reagents, and inferred gene/transcript mappings are target assignments. The sample splits phenotype assertions and retains local stanza text. `Phenotype_not_observed` and explicit local `Not` evidence require negation; missing phenotype data does not. WBRNAi00000002's 100–100 Quantity pair is the curator-confirmed penetrance example, not a universal interpretation of Quantity. Strain and variation annotations remain supported by existing subject classes. The model retains raw background genotype text where no stable AGM exists. No special wild-type versus non-wild-type filter is introduced.

### RGD

PhenoMiner records 57262 and 57263 demonstrate a cohort, age range, sex, strain term, assay, three ordered treatment conditions, doses and durations, quantitative value, standard deviation, standard error and a bounded subset of individual observations. The full cohort size is not the size of that subset. No statistic label or qualitative phenotype link is invented. QTLs Eae6, Eae7 and Eae8 preserve source markers and LOD values. Their linked strains are labeled study strains; source membership alone does not establish mating direction. The QTL profile is preliminary: assembly-resolved coordinates, full crosses and mapping-method detail require further work. Human GWAS findings are not automatically instantiated as Alleles.

### Xenbase and ZFIN

Xenbase distinguishes application stage from observation stage and preserves paper-scoped manipulation contexts. A wild-type line with a manipulation is not automatically a new persistent AGM. Expression phenotypes remain phenotype observations; ordinary wild-type expression belongs to expression modeling. Reused statements retain their source identifiers and decomposition pending an identity policy.

ZFIN assertions are linked to figures, not necessarily cropped images. A figure can have data without an image, including Table 1. Fish, experimental conditions and stage provide the traceability requested in recent media feedback. Normal is not negation. In the samples, unresolved entity superterm/subterm composition is retained as source properties instead of inventing a default relation. The model can express nested relations once their direction is confirmed.

## Evidence, identity and provenance

Evidence can attach to an assertion, qualifier, measurement, treatment, target mapping or derivation. Evidence on a parent is not automatically evidence for every child. Preserve source evidence row identifiers, original abbreviations and with/from identifiers alongside official ECO mappings. Person evidence is distinct from a submitter audit field. Figure support is attached only where the source makes that link; source experiment media stays with the experiment/perturbation. This avoids a hard dependency on the separate media PR while preserving links for its future typed associations.

`source_record_identifiers` retains provider-qualified keys; it does not promise that those keys survive source regeneration. `mod_internal_id` examples show a proposed export key only. DQMs must agree on a stable identity/update contract before production loads. Do not construct identity from a newly minted AGRKB subject ID or mutable display symbol. Do not claim a generated content hash solves changes in assertion content or source retirement.

`PhenotypeSourceProperty` preserves original ordered/scoped values whose mapping remains unresolved. Its use is visible in the coverage report. It is not a substitute for a normalized field when one exists and is understood.

## Curation tables and ingest order

| Independent records / ingest sets | Rationale |
|---|---|
| PhenotypePerturbation / phenotype_perturbation_ingest_set | Reused experimental subject and its reagent/target/background context |
| PhenotypePopulation / phenotype_population_ingest_set | Reused quantitative cohort |
| PhenotypeExperiment / phenotype_experiment_ingest_set | Reused reference-specific context; may refer to perturbations and populations |
| QuantitativeTraitLocus / quantitative_trait_locus_ingest_set | Independently identified mapped locus |
| Existing Gene, Allele, AGM annotation sets | Existing subject categories, extended assertion details |
| Perturbation, experiment and locus annotation sets | Separate typed subjects; do not coerce into another identity class |
| QuantitativePhenotypeObservation / quantitative_phenotype_observation_ingest_set | Independent quantitative result; optional qualitative link |

Owned detail classes do not need independent curator tables or ingest sets by default: evidence, roles, source properties, measurements, treatments, target mappings, derivations, entity expressions, descriptions and individual values are edited with their parent. Physical normalized database tables may still be useful; that is an implementation choice distinct from an independent curation workflow.

Use one standard submission/loading scheme across MODs. Load shared references, ontology/vocabulary terms, genes, alleles, AGMs, reagents and agents first; then perturbations, populations and QTLs; then experiments; then source phenotype annotations; then derived annotations and quantitative observations that reference them. Where a quantitative record has no qualitative link, it can follow its experiment directly. Comparators and derived-to-source links may require a staged resolver or dependency sorting; cycles must be rejected or explicitly staged. Do not rely on JSON property order as an ingest scheduler. Split large annotation sets into separate load files for every MOD; the combined small samples are convenient review fixtures, not a recommendation to bundle production loads differently for different MODs. Before enabling snapshot cleanup, separate provider-owned submitted assertions from curator-owned records.

## Backward compatibility and validation

Existing singular qualifier fields and the three existing phenotype ingest sets remain available. New submissions should use the plural qualifier list and never supply singular and plural forms together; the companion semantic checker enforces this. Disease annotation classes are not edited. New independent DTOs require exactly one submitted identity, and new subject annotation DTOs require their typed subject. Numeric lower limits and QTL probability limits are in LinkML. Recursive entity relationships require a relation when a related entity is supplied and vice versa.

Generated JSON Schema checks structure, types and modeled rules. The companion checks cover bound ordering, counts, nonempty arrays, vocabulary membership and duplicate submitted identities. Neither establishes that production contains each referenced ID, that all ontology terms are current, or that every source-to-target interpretation is approved. Schema-valid examples must not be described as ready for production ingest.

## Questions for curators and model owners

1. **All MODs:** what submitted annotation identifier and update policy will each DQM maintain? Which source keys are stable across regeneration? This is still needed even when biological content is fully represented.
2. **WormBase:** which remaining Quantity pairs mean penetrance, expressivity or another measurement, and what units and denominator rules apply? The known WBRNAi00000002 case is already recorded.
3. **ZFIN:** what exact relations/direction compose entity superterm and subterm; when do ameliorated/exacerbated assertions identify a comparator; how should generated phenotype IDs relate to curated statement identity?
4. **Xenbase:** should shared curxps statements be independently reusable records or owned descriptions linked by source ID? Confirm expression relation direction, statuses and which paper-scoped contexts can resolve to persistent AGMs.
5. **RGD:** does the preliminary QTL profile adequately separate traditional mapped loci from human association signals? What explicit cross, assembly and statistical metadata should be required next? Quantitative-to-qualitative links remain optional.
6. **MGI / all MODs:** provide the official evidence mapping and submitted identities for derived-to-source links. Importing all MGI-derived assertions and their support is already an accepted decision, not a question being reopened.

These questions do not prevent review of the baseline. They do prevent claiming that all conversion choices or production loading behavior are settled.

## Evidence and limits

The analysis rechecked source schemas, constraints, representative joins and relevant counts on December 4. The restored MOD databases are snapshots, not live MOD production. RGD is an explicitly reduced copy; `rgd_import.coverage` was checked before interpreting data. Xenbase and ZFIN export exclusions remain unconfirmed, so empty tables are not evidence that production lacks a feature. WormBase is the frozen WS298 ACEDB source. The Alliance persistent store query was read-only and separate from those snapshots.

The phenotype discussion export contained 32 comments at the initial check. All 12 review exports contained 177 comments. This proposal retains the recorded phenotype decisions through comment 161 and considers the newer media discussions, including ZFIN figure traceability (173/174), MGI allele/genotype image traceability (168), and WormBase experiment-level movie scope (160). Discussion content remains on the existing site with stable keys. Raw internal evidence is not a new public data release; downloads provide bounded examples and reproducible query descriptions.


## Automated review assessment

The first automated review reported an entity-side relation gap. Effective inheritance shows that `PhenotypeAnnotation → Annotation → SingleReferenceAssociation → Association` already supplies the required `relation` field (`core.yaml`, Association slots). The new DTO `phenotype_relation_name` maps to that field; adding another entity relation would duplicate it. Agent/Person submission references now follow the `_curie`/`_curies` convention, QTL names and table descriptions use prefixed fields, and the QTL annotation narrows the existing biological subject. Local owned detail attributes retain concise names where their class provides the context.

Legacy/plural qualifier exclusion is deliberately checked by the accompanying semantic validator, not claimed as a LinkML-enforced rule. Runtime vocabulary names are proposals that must be installed before loading. No current DQM is assumed to submit the new fields already, and no Java or database migration is included.
