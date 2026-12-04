# Proposed class fields

Every new entity class has a corresponding DTO submission form. Owned details inherit audit fields; independent records also inherit provider and identity fields. The table below lists new local fields. See the schema for inherited fields and constraints.

## PhenotypeEvidence

Evidence attached to the containing assertion or detail. A source reference, curator attribution, source evidence key or explicit evidence text must identify its support. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `reference` | `reference_curie` | Reference | optional | Publication or other reference supporting this specific detail. |
| `evidence_codes` | `evidence_code_curies` | ECOTerm | optional list | ECO codes supplied by the source mapping; do not guess codes from assay labels. |
| `source_evidence_type` | `source_evidence_type` | string | optional | Original evidence abbreviation or label, retained alongside any supplied ECO mapping. |
| `source_evidence_identifier` | `source_evidence_identifier` | string | optional | Provider-qualified source evidence row key; it need not be a public stable ID. |
| `attributed_to` | `attributed_to_identifiers` | Person | optional list | Person credited as evidence by the source; not necessarily the submitter. |
| `with_from_identifiers` | `with_from_identifiers` | string | optional list | Original identifiers supporting the assertion; resolve their roles rather than replacing them with an unqualified gene list. |
| `evidence_text` | `evidence_text` | string | optional | Original evidence statement or a clearly labeled interpretation provenance. |
| `figure_identifiers` | `figure_identifiers` | string | optional list | Source figure/panel identifiers actually linked to this assertion. Do not infer annotation support from an experiment-level movie. |
## PhenotypeSourceProperty

An owned, ordered source property with optional local evidence. Preserve unknown semantics explicitly rather than inventing a normalized value. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `property_name` | `property_name` | string | required | Original source field or tag name. |
| `value_text` | `value_text` | string | required | Original textual value, including units or source identifiers. |
| `source_path` | `source_path` | string | optional | Source table/column or ACEDB tag path. |
| `rank` | `rank` | integer | optional | Original order or stanza index, where meaningful. |
| `phenotype_evidence` | `phenotype_evidence_dtos` | PhenotypeEvidence | optional list | Evidence scoped to this record or owned detail; it is not automatically support for sibling details. |
## PhenotypeAgentRole

A role-qualified agent or source-named center/resource. MGI phenotyping and interpretation centers remain distinct. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `role` | `role_name` | VocabularyTerm | required | Term from phenotype agent roles. |
| `agent` | `agent_identifier` | Agent | optional | Resolved person, laboratory or organization if available. |
| `agent_name` | `agent_name` | string | optional | Original name when no resolvable Agent identity is available. |
| `source_agent_identifier` | `source_agent_identifier` | string | optional | Original identifier even when not a local Agent reference. |
| `phenotype_evidence` | `phenotype_evidence_dtos` | PhenotypeEvidence | optional list | Evidence scoped to this record or owned detail; it is not automatically support for sibling details. |
## PhenotypeEntityExpression

Recursive affected-entity expression. The first entity may be an ontology term or a genomic entity; a relation qualifies a nested related entity. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `entity` | `entity_curie` | OntologyTerm | optional | Ontology entity, including anatomy, stage, process, cellular component or chemical. |
| `genomic_entity` | `genomic_entity_identifier` | GenomicEntity | optional | Gene or other genomic entity in an expression phenotype. |
| `source_entity_identifier` | `source_entity_identifier` | string | optional | Unresolved original entity identifier; must not be invented. |
| `entity_label` | `entity_label` | string | optional | Original entity label, retained without requiring successful identifier resolution. |
| `entity_relation` | `entity_relation_curie` | OntologyTerm | optional | Relation joining this entity to related_entity; retain source relation semantics. |
| `related_entity` | `related_entity_dto` | PhenotypeEntityExpression | optional | Nested entity, allowing more than one level of composition. |
## PhenotypeDescription

An owned structured phenotype description. It is a definition used by an assertion, not an additional observation. Normal/abnormal qualifiers and assertion negation remain separate. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `entity` | `entity_dto` | PhenotypeEntityExpression | optional | Primary affected entity. |
| `quality` | `quality_curie` | OntologyTerm | optional | PATO or source phenotype quality; preserve the supplied term. |
| `related_entity` | `related_entity_dto` | PhenotypeEntityExpression | optional | Second affected entity for relational qualities. |
| `source_description_identifier` | `source_description_identifier` | string | optional | Original phenotype or expression-definition key. |
| `source_statement` | `source_statement` | string | optional | Source narrative or readable composed statement. |
| `source_properties` | `source_property_dtos` | PhenotypeSourceProperty | optional list | Exact source fields whose normalized mapping is incomplete or whose original wording must be retained. Not a replacement for available structured fields. |
## PhenotypeMeasurement

A typed quantitative outcome or statistic. Treatment doses belong to PhenotypeTreatment. Unknown Quantity meanings remain source properties until resolved. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `measurement_type` | `measurement_type_name` | VocabularyTerm | required | Term from phenotype measurement types. |
| `measured_trait` | `measured_trait_curie` | OntologyTerm | optional | CMO, VT or other supplied measurement/trait term. |
| `value` | `value` | double | optional | Scalar measured value. |
| `lower_bound` | `lower_bound` | double | optional | Lower bound of a reported interval. |
| `upper_bound` | `upper_bound` | double | optional | Upper bound of a reported interval. |
| `unit` | `unit_curie` | OntologyTerm | optional | Unit ontology term when supplied. |
| `unit_label` | `unit_label` | string | optional | Source unit label; retain when no ontology mapping has been agreed. |
| `statistic` | `statistic_name` | VocabularyTerm | optional | Term from phenotype statistic types; do not assume a scalar is a mean. |
| `standard_deviation` | `standard_deviation` | double | optional | Reported standard deviation. |
| `standard_error` | `standard_error` | double | optional | Reported standard error of the mean. |
| `error_value` | `error_value` | double | optional | Reported uncertainty whose type is not established. |
| `sample_size` | `sample_size` | integer | optional | Number of independent observations supporting this outcome, if supplied. |
| `numerator` | `numerator` | integer | optional | Observed count for a reported proportion. |
| `denominator` | `denominator` | integer | optional | Total assessed for a reported proportion. |
| `source_value` | `source_value` | string | optional | Original quantity string or pair; retain when interpreting a source value. |
| `phenotype_evidence` | `phenotype_evidence_dtos` | PhenotypeEvidence | optional list | Evidence scoped to this record or owned detail; it is not automatically support for sibling details. |
## PhenotypeTargetMapping

A target assignment for a perturbation, distinct from a phenotype attribution. Preserve automated multi-target mappings and their provenance. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `target` | `target_identifier` | GenomicEntity | optional | Resolved target gene/transcript/genomic entity. |
| `source_target_identifier` | `source_target_identifier` | string | optional | Original target identifier when unresolved or to preserve the source namespace. |
| `mapping_type` | `mapping_type_name` | VocabularyTerm | required | Term from phenotype target mapping types. |
| `mapping_method` | `mapping_method` | string | optional | Original mapping method/pipeline label or explicit derivation description. |
| `phenotype_evidence` | `phenotype_evidence_dtos` | PhenotypeEvidence | optional list | Evidence scoped to this record or owned detail; it is not automatically support for sibling details. |
## PhenotypeTreatment

A scoped treatment or reagent application, retaining application stage, location and dose separately from observed outcomes. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `treatment_type` | `treatment_type_name` | VocabularyTerm | optional | Term from phenotype treatment types. |
| `condition_term` | `condition_term_curie` | OntologyTerm | optional | Original treatment/condition ontology term. |
| `reagent` | `reagent_identifier` | Reagent | optional | Existing reagent used in this application. |
| `source_reagent_identifier` | `source_reagent_identifier` | string | optional | Original reagent identifier when no local reagent mapping is established. |
| `chemical` | `chemical_curie` | CHEBITerm | optional | Chemical treatment when identified. |
| `application_method` | `application_method_curie` | OntologyTerm | optional | Original application method term. |
| `application_site` | `application_site_curie` | OntologyTerm | optional | Original application site term. |
| `application_stage` | `application_stage_dto` | TemporalContext | optional | Timing of manipulation, not observation stage. |
| `dose_text` | `dose_text` | string | optional | Verbatim source dose. |
| `dose_value` | `dose_value` | double | optional | Normalized dose only when its meaning is established. |
| `dose_lower_bound` | `dose_lower_bound` | double | optional | Lower bound of applied dose. |
| `dose_upper_bound` | `dose_upper_bound` | double | optional | Upper bound of applied dose. |
| `dose_unit_label` | `dose_unit_label` | string | optional | Dose units as supplied. |
| `duration_lower_seconds` | `duration_lower_seconds` | double | optional | Lower reported duration in seconds. |
| `duration_upper_seconds` | `duration_upper_seconds` | double | optional | Upper reported duration in seconds. |
| `target_mappings` | `target_mapping_dtos` | PhenotypeTargetMapping | optional list | Targets of this application, with their source/inference roles. |
| `description` | `description` | string | optional | Source treatment description. |
| `phenotype_evidence` | `phenotype_evidence_dtos` | PhenotypeEvidence | optional list | Evidence scoped to this record or owned detail; it is not automatically support for sibling details. |
| `source_properties` | `source_property_dtos` | PhenotypeSourceProperty | optional list | Exact source fields whose normalized mapping is incomplete or whose original wording must be retained. Not a replacement for available structured fields. |
## PhenotypeDerivation

Provenance for a projected or computationally generated phenotype assertion. Different source genotype/reference contexts are not duplicate experiments. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `derivation_type` | `derivation_type_name` | VocabularyTerm | required | Term from phenotype derivation types. |
| `source_annotations` | `source_annotation_identifiers` | PhenotypeAnnotation | optional list | Resolved source annotations when available. |
| `source_genotypes` | `source_genotype_identifiers` | AffectedGenomicModel | optional list | Source genotype context supporting a projection. |
| `source_record_identifiers` | `source_record_identifiers` | string | optional list | Provider-qualified internal source keys retained for traceability; not claims of stable public annotation IDs. |
| `method` | `method` | string | optional | Supplied derivation method or mapping rule; do not invent an algorithm. |
| `phenotype_evidence` | `phenotype_evidence_dtos` | PhenotypeEvidence | optional list | Evidence scoped to this record or owned detail; it is not automatically support for sibling details. |
## PhenotypePerturbation

A separately identified experimental perturbation such as a WormBase RNAi record. This is the perturbation subject, not its reagent, target gene or genetic background. Background is preserved on the perturbation/context; records must not be merged only by reagent or targets. Parent: `SubmittedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `perturbation_type` | `perturbation_type_name` | VocabularyTerm | required | Term from phenotype perturbation types. |
| `taxon` | `taxon_curie` | NCBITaxonTerm | required | Taxon actually perturbed. |
| `background_agms` | `background_agm_identifiers` | AffectedGenomicModel | optional list | Explicit persistent background strain/genotype identities. |
| `background_genotype_text` | `background_genotype_text` | string | optional | Verbatim unparsed background genotype; do not manufacture an AGM. |
| `laboratory_strain_text` | `laboratory_strain_text` | string | optional | Source laboratory-strain text. |
| `treatments` | `treatment_dtos` | PhenotypeTreatment | optional list | Actual materials and treatment applications. |
| `target_mappings` | `target_mapping_dtos` | PhenotypeTargetMapping | optional list | Explicit or inferred targets; not the phenotype subject. |
| `references` | `reference_curies` | Reference | optional list | References attached to the perturbation record. |
| `source_media_identifiers` | `source_media_identifiers` | string | optional list | Experiment/perturbation-level movies or other media; do not copy to every phenotype as direct evidence. |
| `description` | `description` | string | optional | Source perturbation description. |
| `agent_roles` | `agent_role_dtos` | PhenotypeAgentRole | optional list | People, laboratories, centers and resources in distinct roles. |
| `source_record_identifiers` | `source_record_identifiers` | string | optional list | Provider-qualified internal source keys retained for traceability; not claims of stable public annotation IDs. |
| `source_properties` | `source_property_dtos` | PhenotypeSourceProperty | optional list | Exact source fields whose normalized mapping is incomplete or whose original wording must be retained. Not a replacement for available structured fields. |
## PhenotypePopulation

A separately identified study cohort or sample, such as an RGD PhenoMiner sample. It is not an AGM and need not carry a qualitative phenotype annotation. Parent: `SubmittedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `taxon` | `taxon_curie` | NCBITaxonTerm | required | Organism taxon of the population. |
| `background_agms` | `background_agm_identifiers` | AffectedGenomicModel | optional list | Persistent strain/genotype identities when supplied. |
| `strain_term` | `strain_term_curie` | OntologyTerm | optional | Source strain ontology term, distinct from an AGM ID. |
| `genetic_sex` | `genetic_sex_name` | VocabularyTerm | optional | Existing Genetic Sex vocabulary; preserve ambiguous source sex separately. |
| `source_sex_text` | `source_sex_text` | string | optional | Original sex label, including ambiguous NA. |
| `sample_size` | `sample_size` | integer | optional | Reported number of animals or biological samples. |
| `age_lower_days` | `age_lower_days` | double | optional | Lower age in days from birth. |
| `age_upper_days` | `age_upper_days` | double | optional | Upper age in days from birth. |
| `life_stage_text` | `life_stage_text` | string | optional | Source life stage label. |
| `anatomical_source` | `anatomical_source_curie` | OntologyTerm | optional | Tissue/cell source when available. |
| `description` | `description` | string | optional | Source sample description. |
| `source_record_identifiers` | `source_record_identifiers` | string | optional list | Provider-qualified internal source keys retained for traceability; not claims of stable public annotation IDs. |
| `source_properties` | `source_property_dtos` | PhenotypeSourceProperty | optional list | Exact source fields whose normalized mapping is incomplete or whose original wording must be retained. Not a replacement for available structured fields. |
## PhenotypeExperiment

Paper-scoped or source-identified phenotype observation context. It can reference a persistent background without inventing a persistent line-reagent AGM. A ConditionRelation remains a condition group; a wild-type expression experiment is not merged with an expression phenotype. Parent: `SubmittedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `reference` | `reference_curie` | Reference | required | Reference defining the experiment context. |
| `taxon` | `taxon_curie` | NCBITaxonTerm | optional | Taxon when established. |
| `background_agms` | `background_agm_identifiers` | AffectedGenomicModel | optional list | Existing background strain/genotype/fish identifiers. |
| `background_genotype_text` | `background_genotype_text` | string | optional | Unparsed source background genotype. |
| `laboratory_strain_text` | `laboratory_strain_text` | string | optional | Individual lab strain text, separate from a reference-strain AGM. |
| `perturbations` | `perturbation_identifiers` | PhenotypePerturbation | optional list | Identified perturbations used in this experiment. |
| `population` | `population_identifier` | PhenotypePopulation | optional | Identified cohort/sample when used. |
| `condition_relations` | `condition_relation_dtos` | ConditionRelation | optional list | Complete condition groups; separate SGD group IDs require separate contexts/annotations. |
| `treatments` | `treatment_dtos` | PhenotypeTreatment | optional list | Manipulations performed in the experiment. |
| `assay_terms` | `assay_term_curies` | OntologyTerm | optional list | Source assay or experimental-method terms; distinct from ECO evidence codes. |
| `mutant_type` | `mutant_type_curie` | OntologyTerm | optional | Source mutant-category term, such as an APO category. |
| `reporter_source_identifier` | `reporter_source_identifier` | string | optional | Original source reporter identifier; not automatically a gene or reagent ID. |
| `observation_stage` | `observation_stage_dto` | TemporalContext | optional | Stage/age interval at observation, distinct from treatment timing or a stage affected by the phenotype. |
| `description` | `description` | string | optional | Original context or protocol description. |
| `source_media_identifiers` | `source_media_identifiers` | string | optional list | Source figures/panels/movies linked to this context. |
| `agent_roles` | `agent_role_dtos` | PhenotypeAgentRole | optional list | People, laboratories, centers and resources in distinct roles. |
| `source_record_identifiers` | `source_record_identifiers` | string | optional list | Provider-qualified internal source keys retained for traceability; not claims of stable public annotation IDs. |
| `source_properties` | `source_property_dtos` | PhenotypeSourceProperty | optional list | Exact source fields whose normalized mapping is incomplete or whose original wording must be retained. Not a replacement for available structured fields. |
## QuantitativePhenotypeObservation

A quantitative observation with its own identity and experiment/population context. No qualitative phenotype annotation is required. Source statistics and links to individual data are retained separately. Parent: `SubmittedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `experiment` | `experiment_identifier` | PhenotypeExperiment | required | Source experiment context. |
| `population` | `population_identifier` | PhenotypePopulation | optional | Sample/cohort measured. |
| `measurement` | `measurement_dto` | PhenotypeMeasurement | required | Outcome measurement and statistics. |
| `assay_term` | `assay_term_curie` | OntologyTerm | optional | Measurement-method term when supplied. |
| `qualitative_annotations` | `qualitative_annotation_identifiers` | PhenotypeAnnotation | optional list | Optional links only when the source explicitly links a qualitative assertion. |
| `individual_data_url` | `individual_data_url` | uri | optional | Source page or file providing individual measurements, if actually supplied. |
| `individual_values` | `individual_value_dtos` | PhenotypeIndividualValue | optional list | Optional individual observations; source animal IDs are scoped to the source study. |
| `phenotype_evidence` | `phenotype_evidence_dtos` | PhenotypeEvidence | optional list | Evidence scoped to this record or owned detail; it is not automatically support for sibling details. |
| `source_record_identifiers` | `source_record_identifiers` | string | optional list | Provider-qualified internal source keys retained for traceability; not claims of stable public annotation IDs. |
| `source_properties` | `source_property_dtos` | PhenotypeSourceProperty | optional list | Exact source fields whose normalized mapping is incomplete or whose original wording must be retained. Not a replacement for available structured fields. |
## PhenotypeIndividualValue

An individual measurement belonging to a quantitative observation, without treating a local animal identifier as an AGM. Parent: `AuditedObject`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `source_individual_identifier` | `source_individual_identifier` | string | required | Study-qualified source animal/sample identifier. |
| `value` | `value` | double | required | Source individual measured value. |
| `source_record_identifier` | `source_record_identifier` | string | optional | Original individual measurement key. |
| `phenotype_evidence` | `phenotype_evidence_dtos` | PhenotypeEvidence | optional list | Evidence scoped to this record or owned detail; it is not automatically support for sibling details. |
## PerturbationPhenotypeAnnotation

Phenotype assertion attributed to an explicitly identified perturbation, with strain/genotype retained as background. Parent: `PhenotypeAnnotation`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `phenotype_perturbation_subject` | `phenotype_perturbation_subject_identifier` | PhenotypePerturbation | required | Actual subject of this assertion. |
## ExperimentPhenotypeAnnotation

Phenotype assertion attributed to an explicitly identified paper-scoped experimental subject, without inventing a persistent AGM. Parent: `PhenotypeAnnotation`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `phenotype_experiment_subject` | `phenotype_experiment_subject_identifier` | PhenotypeExperiment | required | Actual subject of this assertion. |
## QuantitativeTraitLocus

A source-defined mapped quantitative trait locus. Marker bounds and linkage statistics are preserved without claiming a resolved causal gene or allele. Parent: `GenomicEntity`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `symbol` | `symbol` | string | required | Source QTL symbol. |
| `name` | `name` | string | optional | Source QTL name. |
| `chromosome_label` | `chromosome_label` | string | optional | Source chromosome label; coordinates require an assembly and are not inferred from this label. |
| `flanking_marker_identifiers` | `flanking_marker_identifiers` | string | optional list | Source markers defining the reported interval, ordered as supplied. |
| `peak_marker_identifier` | `peak_marker_identifier` | string | optional | Source peak marker identifier. |
| `study_strains` | `study_strain_identifiers` | AffectedGenomicModel | optional list | Source-linked mapping strains; membership alone does not assert cross direction. |
| `lod_score` | `lod_score` | double | optional | Reported logarithm-of-odds linkage score. |
| `p_value` | `p_value` | double | optional | Reported probability. |
| `variance_explained` | `variance_explained` | double | optional | Source variance value; preserve units and interpretation in source properties until agreed. |
| `references` | `reference_curies` | Reference | optional list | References supplied with the locus. |
| `source_record_identifiers` | `source_record_identifiers` | string | optional list | Provider-qualified internal source keys retained for traceability; not claims of stable public annotation IDs. |
| `source_properties` | `source_property_dtos` | PhenotypeSourceProperty | optional list | Exact source fields whose normalized mapping is incomplete or whose original wording must be retained. Not a replacement for available structured fields. |
## LocusPhenotypeAnnotation

Phenotype attributed to a mapped QTL, not to an invented causal allele. Parent: `PhenotypeAnnotation`.

| Entity field | DTO field | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `phenotype_locus_subject` | `phenotype_locus_subject_identifier` | QuantitativeTraitLocus | required | Mapped locus subject. |
