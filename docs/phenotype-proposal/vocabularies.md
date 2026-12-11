# Proposed phenotype vocabularies

These are review proposals, not deployed term lists. VocabularyTerm references remain extensible; the LinkML schema does not enforce these names as closed enums. Existing production terms are identified below. An ingest validator must check that selected vocabulary terms and ontology accessions exist.

Normal/abnormal status, assertion negation, quantitative outcome and genotype-to-gene derivation are different concepts. Do not encode them in one qualifier field. Retain FlyBase FBcv qualifiers and stages, SGD APO qualifiers, and other supplied ontology terms in their typed fields rather than translating them to these small lists without an agreed mapping.

## Phenotype relation

Existing vocabulary; reuse. Fields: `phenotype_relation_name (DTO); relation (entity)`.

| Term | Definition |
|---|---|
| has_phenotype | The subject exhibits the phenotype asserted in this record. Explicit assertion negation is represented separately. |

## Phenotype qualifier tag

Proposed shared tags; ontology qualifiers remain available. Fields: `PhenotypeQualifierDTO.qualifier_tag_name`.

| Term | Definition |
|---|---|
| normal | The source reports a normal outcome for the assessed feature; this is not assertion negation. |
| abnormal | The source reports deviation from its normal reference state. |
| ameliorated | The source reports a less severe phenotype relative to a comparison context. The comparator and scale must be retained when supplied. |
| exacerbated | The source reports a more severe phenotype relative to a comparison context. The comparator and scale must be retained when supplied. |

## Phenotype perturbation type

Proposed; extensible. Fields: `PhenotypePerturbationDTO.perturbation_type_name`.

| Term | Definition |
|---|---|
| RNA interference | An experimental RNA interference perturbation, distinct from its material reagent and inferred target genes. |
| sequence-targeted perturbation | An experimentally defined perturbation using a sequence-targeting reagent; the source must identify the mechanism in the context. |
| compound treatment | An experimental perturbation produced by a chemical compound or mixture. |
| transient expression | An experimental perturbation produced by transient introduction or expression of a product. |
| combined perturbation | A source-defined combination of perturbations treated as one experimental subject; its components remain explicit. |

## Phenotype treatment type

Proposed; source application-method terms are separate. Fields: `PhenotypeTreatmentDTO.treatment_type_name`.

| Term | Definition |
|---|---|
| RNA interference | Application of RNA interference material or a source-described RNAi treatment. |
| experimental treatment | A source-described intervention for which the more precise mechanism is supplied in treatment fields or original text. |
| environmental condition | An environmental exposure or assay condition, including temperature or medium. |
| chemical exposure | Application of a defined chemical or mixture. |
| reagent application | Application of an identified experimental reagent. |
| control treatment | A treatment explicitly designated as a control by the source; absence of treatment is not automatically a control. |

## Phenotype measurement type

Proposed; unit and statistical summary are separate. Fields: `PhenotypeMeasurementDTO.measurement_type_name`.

| Term | Definition |
|---|---|
| measured trait | A numerical value of the trait identified by measured_trait; no mean or distribution is implied. |
| penetrance | The fraction or percentage of assessed individuals exhibiting the phenotype. Numerator, denominator and unit are retained when known. |
| expressivity | The reported extent or severity of phenotype manifestation on the source-defined scale. |
| count | The number of observed events, individuals or other explicitly identified units. |
| proportion | A dimensionless fraction of a defined total; percent units must be distinguished from fractions. |
| latency | Elapsed time from the stated origin to an observed event. |
| duration | Length of time for which an observed phenotype persists, distinct from treatment duration. |

## Phenotype statistic type

Proposed; populate only when source identifies the statistic. Fields: `PhenotypeMeasurementDTO.statistic_name`.

| Term | Definition |
|---|---|
| mean | Arithmetic mean of the stated observations. |
| median | Median of the stated observations. |
| minimum | Smallest observed value. |
| maximum | Largest observed value. |
| range | An explicitly reported lower-to-upper range. |
| individual value | Measurement from one identified experimental individual. |
| estimated value | A source-reported estimate; its method and uncertainty must be retained. |

## Phenotype target mapping type

Proposed; mapping evidence is not phenotype evidence. Fields: `PhenotypeTargetMappingDTO.mapping_type_name`.

| Term | Definition |
|---|---|
| source assignment | A target assignment recorded by the source without asserting a more specific derivation mechanism. |
| automated inference | A target assigned by a computational procedure; retain the original method and evidence. |
| curated assignment | A target explicitly assigned through source curation. |
| experimentally supported | A target assignment supported by source experimental evidence; this does not by itself prove a phenotype relationship. |

## Phenotype derivation type

Proposed; source links required. Fields: `PhenotypeDerivationDTO.derivation_type_name`.

| Term | Definition |
|---|---|
| source projection | An assertion projected by the source from one or more annotated contexts to another subject. |
| genotype-to-gene projection | A source-supported projection from genotype phenotype evidence to a gene. |
| genotype-to-allele projection | A source-supported projection from genotype phenotype evidence to an allele. |
| ontology inference | An assertion generated by a documented ontology reasoning rule, retaining its originating annotations. |

## Phenotype agent role

Proposed; reuse existing Agent identities where available. Fields: `PhenotypeAgentRoleDTO.role_name`.

| Term | Definition |
|---|---|
| phenotyping center | Organization or center that performed phenotype measurements. |
| data interpretation center | Organization or center that interpreted phenotype data. |
| resource | Named source resource or program associated with the assertion. |
| laboratory | Laboratory associated with the experiment or assertion. |
| curator | Person or organization responsible for the recorded curation contribution. |
| submitter | Person or organization submitting the data; not automatically its experimental author. |

## Genetic Sex

Existing production vocabulary; reuse. Fields: `genetic_sex_name`.

| Term | Definition |
|---|---|
| female | Source identifies the assessed subject or group as female. |
| male | Source identifies the assessed subject or group as male. |
| hermaphrodite | Source identifies the assessed subject or group as hermaphrodite. |
| pooled sexes | Source explicitly reports a pool containing more than one sex. |
| unknown sex | Sex is unknown or unspecified; a source code conflating several meanings is retained separately instead of forced into this term. |

## Existing ontology terms

| Meaning | Reused source vocabulary / field | Handling |
|---|---|---|
| Phenotype terms | MP, WBPhenotype, XPO and supplied phenotype ontologies | Retain the actual accession and source label. |
| Phenotype qualities | PATO; SGD APO observable/qualifier terms; FlyBase FBcv qualifiers | Do not infer “negated” from normal or qualitative modifiers. |
| Affected entities | ZFA, XAO, UBERON, GO, other source ontology entities, or genomic-entity IDs | Preserve ordered relational composition and its relation; unresolved composition remains explicit source data. |
| Relations in entity expressions | Source RO or other ontology relation | No default part_of or relation direction is assigned. |
| Stage | ZFS, FBdv, XAO developmental terms and other source stage vocabularies | Manipulation stage and observation stage have separate fields. |
| Evidence | ECO | Use supplied MOD mappings, not guessed mappings from assay names. Existing evidence_curie is a Reference identifier, not an ECO slot. |
| Assays / methods | APO, MMO, XED and supplied source terms | Keep assay, evidence and mutant type distinct. |
| Quantitative trait | CMO, VT or source trait ontology | An outcome is not a qualitative annotation unless the source actually supplies that assertion. |
| Treatment / chemistry | XCO, ZECO, CHEBI and source terms | Preserve duration, dose, unit and ordinal/group membership. |
| Units | Supplied unit ontology terms; original unit_label when unresolved | Do not normalize percentages, concentrations or intervals without their semantics. |

The small proposed lists above are complete for this draft. The external ontologies are reused, not redefined here; the MOD samples list their actual accessions. Additional terms can be added following curator review. New term labels must not be treated as already installed in curation software.
