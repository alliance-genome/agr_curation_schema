# Class and field coverage

The source samples are deliberately bounded. Presence in a sample demonstrates a submission shape, not a complete MOD export or approved ontology mapping. A field without a real-source example remains explicitly untested for source conversion. The separate TEST file is synthetic.

## PhenotypeEvidence

| DTO field | Sample coverage |
|---|---|
| `reference_curie` | FB, MGI, RGD, SGD, WB, XB, ZFIN |
| `evidence_code_curies` | Synthetic test only |
| `source_evidence_type` | MGI, RGD |
| `source_evidence_identifier` | FB, MGI, RGD, SGD, WB, XB, ZFIN |
| `attributed_to_curies` | Synthetic test only |
| `with_from_identifiers` | Synthetic test only |
| `evidence_text` | Synthetic test only |
| `figure_identifiers` | ZFIN |
## PhenotypeSourceProperty

| DTO field | Sample coverage |
|---|---|
| `property_name` | FB, MGI, RGD, SGD, WB, XB, ZFIN |
| `value_text` | FB, MGI, RGD, SGD, WB, XB, ZFIN |
| `source_path` | MGI, SGD, WB, XB |
| `rank` | No selected source example; source conversion still to test |
| `phenotype_evidence_dtos` | No selected source example; source conversion still to test |
## PhenotypeAgentRole

| DTO field | Sample coverage |
|---|---|
| `role_name` | MGI |
| `agent_curie` | No selected source example; source conversion still to test |
| `agent_name` | MGI |
| `source_agent_identifier` | No selected source example; source conversion still to test |
| `phenotype_evidence_dtos` | No selected source example; source conversion still to test |
## PhenotypeEntityExpression

| DTO field | Sample coverage |
|---|---|
| `entity_curie` | XB, ZFIN |
| `genomic_entity_identifier` | XB |
| `source_entity_identifier` | XB |
| `entity_label` | XB, ZFIN |
| `entity_relation_curie` | XB |
| `related_entity_dto` | XB |
## PhenotypeDescription

| DTO field | Sample coverage |
|---|---|
| `entity_dto` | XB, ZFIN |
| `quality_curie` | XB, ZFIN |
| `related_entity_dto` | ZFIN |
| `source_description_identifier` | XB, ZFIN |
| `source_statement` | XB |
| `source_property_dtos` | XB, ZFIN |
## PhenotypeMeasurement

| DTO field | Sample coverage |
|---|---|
| `measurement_type_name` | RGD |
| `measured_trait_curie` | RGD |
| `value` | RGD |
| `lower_bound` | No selected source example; source conversion still to test |
| `upper_bound` | No selected source example; source conversion still to test |
| `unit_curie` | No selected source example; source conversion still to test |
| `unit_label` | RGD |
| `statistic_name` | No selected source example; source conversion still to test |
| `standard_deviation` | RGD |
| `standard_error` | RGD |
| `error_value` | No selected source example; source conversion still to test |
| `sample_size` | RGD |
| `numerator` | Synthetic test only |
| `denominator` | Synthetic test only |
| `source_value` | Synthetic test only |
| `phenotype_evidence_dtos` | No selected source example; source conversion still to test |
## PhenotypeTargetMapping

| DTO field | Sample coverage |
|---|---|
| `target_identifier` | WB |
| `source_target_identifier` | No selected source example; source conversion still to test |
| `mapping_type_name` | WB |
| `mapping_method` | WB |
| `phenotype_evidence_dtos` | No selected source example; source conversion still to test |
## PhenotypeTreatment

| DTO field | Sample coverage |
|---|---|
| `treatment_type_name` | RGD, SGD, WB, XB |
| `condition_term_curie` | RGD |
| `reagent_identifier` | No selected source example; source conversion still to test |
| `source_reagent_identifier` | WB |
| `chemical_curie` | No selected source example; source conversion still to test |
| `application_method_curie` | XB |
| `application_site_curie` | XB |
| `application_stage_dto` | XB |
| `dose_text` | XB |
| `dose_value` | No selected source example; source conversion still to test |
| `dose_lower_bound` | RGD |
| `dose_upper_bound` | RGD |
| `dose_unit_label` | RGD |
| `duration_lower_seconds` | RGD |
| `duration_upper_seconds` | RGD |
| `target_mapping_dtos` | No selected source example; source conversion still to test |
| `treatment_description` | SGD, XB |
| `phenotype_evidence_dtos` | No selected source example; source conversion still to test |
| `source_property_dtos` | RGD, SGD, XB |
## PhenotypeDerivation

| DTO field | Sample coverage |
|---|---|
| `derivation_type_name` | MGI |
| `source_annotation_identifiers` | No selected source example; source conversion still to test |
| `source_genotype_identifiers` | MGI |
| `source_record_identifiers` | MGI |
| `method` | No selected source example; source conversion still to test |
| `phenotype_evidence_dtos` | MGI |
## PhenotypePerturbation

| DTO field | Sample coverage |
|---|---|
| `perturbation_type_name` | WB |
| `taxon_curie` | WB |
| `background_agm_identifiers` | No selected source example; source conversion still to test |
| `background_genotype_text` | No selected source example; source conversion still to test |
| `laboratory_strain_text` | WB |
| `treatment_dtos` | WB |
| `target_mapping_dtos` | WB |
| `reference_curies` | WB |
| `source_media_identifiers` | No selected source example; source conversion still to test |
| `perturbation_description` | No selected source example; source conversion still to test |
| `agent_role_dtos` | No selected source example; source conversion still to test |
| `source_record_identifiers` | WB |
| `source_property_dtos` | No selected source example; source conversion still to test |
## PhenotypePopulation

| DTO field | Sample coverage |
|---|---|
| `taxon_curie` | RGD |
| `background_agm_identifiers` | No selected source example; source conversion still to test |
| `strain_term_curie` | RGD |
| `genetic_sex_name` | RGD |
| `source_sex_text` | RGD |
| `sample_size` | RGD |
| `age_lower_days` | RGD |
| `age_upper_days` | RGD |
| `life_stage_text` | RGD |
| `anatomical_source_curie` | No selected source example; source conversion still to test |
| `population_description` | No selected source example; source conversion still to test |
| `source_record_identifiers` | No selected source example; source conversion still to test |
| `source_property_dtos` | No selected source example; source conversion still to test |
## PhenotypeExperiment

| DTO field | Sample coverage |
|---|---|
| `reference_curie` | RGD, SGD, XB, ZFIN |
| `taxon_curie` | RGD |
| `background_agm_identifiers` | ZFIN |
| `background_genotype_text` | No selected source example; source conversion still to test |
| `laboratory_strain_text` | SGD |
| `perturbation_identifiers` | No selected source example; source conversion still to test |
| `population_identifier` | RGD |
| `condition_relation_dtos` | No selected source example; source conversion still to test |
| `treatment_dtos` | RGD, SGD, XB |
| `assay_term_curies` | RGD, SGD, XB |
| `mutant_type_curie` | SGD |
| `reporter_source_identifier` | No selected source example; source conversion still to test |
| `observation_stage_dto` | XB, ZFIN |
| `experiment_description` | RGD, XB |
| `source_media_identifiers` | No selected source example; source conversion still to test |
| `agent_role_dtos` | No selected source example; source conversion still to test |
| `source_record_identifiers` | RGD, ZFIN |
| `source_property_dtos` | RGD, SGD, XB, ZFIN |
## QuantitativePhenotypeObservation

| DTO field | Sample coverage |
|---|---|
| `experiment_identifier` | RGD |
| `population_identifier` | RGD |
| `measurement_dto` | RGD |
| `assay_term_curie` | No selected source example; source conversion still to test |
| `qualitative_annotation_identifiers` | No selected source example; source conversion still to test |
| `individual_data_url` | No selected source example; source conversion still to test |
| `individual_value_dtos` | RGD |
| `phenotype_evidence_dtos` | RGD |
| `source_record_identifiers` | No selected source example; source conversion still to test |
| `source_property_dtos` | No selected source example; source conversion still to test |
## PhenotypeIndividualValue

| DTO field | Sample coverage |
|---|---|
| `source_individual_identifier` | RGD |
| `value` | RGD |
| `source_record_identifier` | RGD |
| `phenotype_evidence_dtos` | No selected source example; source conversion still to test |
## PhenotypeAnnotation

| DTO field | Sample coverage |
|---|---|
| `phenotype_qualifier_dtos` | FB, MGI, SGD, XB, ZFIN |
| `phenotype_description_dto` | XB, ZFIN |
| `phenotype_experiment_identifier` | SGD, XB, ZFIN |
| `observation_stage_dto` | ZFIN |
| `genetic_sex_name` | MGI |
| `source_sex_text` | MGI |
| `measurement_dtos` | Synthetic test only |
| `derivation_dtos` | MGI |
| `comparison_context` | Synthetic test only |
| `comparator_experiment_identifier` | Synthetic test only |
| `phenotype_evidence_dtos` | FB, MGI, RGD, SGD, WB, XB, ZFIN |
| `agent_role_dtos` | MGI |
| `source_record_identifiers` | MGI, SGD |
| `source_property_dtos` | FB, MGI, WB |
| `phenotype_relation_name` | FB, MGI, RGD, SGD, WB, XB, ZFIN |
## PerturbationPhenotypeAnnotation

| DTO field | Sample coverage |
|---|---|
| `phenotype_perturbation_subject_identifier` | WB |
## ExperimentPhenotypeAnnotation

| DTO field | Sample coverage |
|---|---|
| `phenotype_experiment_subject_identifier` | XB |
## QuantitativeTraitLocus

| DTO field | Sample coverage |
|---|---|
| `qtl_symbol` | RGD |
| `qtl_full_name` | RGD |
| `chromosome_label` | RGD |
| `flanking_marker_identifiers` | RGD |
| `peak_marker_identifier` | RGD |
| `study_strain_identifiers` | RGD |
| `lod_score` | RGD |
| `p_value` | No selected source example; source conversion still to test |
| `variance_explained` | No selected source example; source conversion still to test |
| `reference_curies` | No selected source example; source conversion still to test |
| `source_record_identifiers` | RGD |
| `source_property_dtos` | No selected source example; source conversion still to test |
## LocusPhenotypeAnnotation

| DTO field | Sample coverage |
|---|---|
| `locus_identifier` | RGD |

## Coverage limits

This sample set emphasizes the distinct observation grains and fields supported by the selected records. It does not claim to cover every optional field. Remaining real-source test targets include additional WormBase local evidence/assay/sex/duration patterns and ordinary allele/strain examples, FlyBase narrative-only statements and insertion-remapped identities, MGI allele/non-mouse projections and note types, SGD reporter/assay combinations, and source-linked comparators. No fabricated MOD examples fill those gaps.
