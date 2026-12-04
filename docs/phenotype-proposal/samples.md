# Sample phenotype submissions

These files validate against the proposed schema, not released main or a deployed loader. `linkml_version` deliberately identifies this unmerged proposal; it is not a new official release number. WB is labeled WS298. Other source releases are the installed snapshots, with provenance and limitations in the analysis.

| MOD | Records | Ingest sets | Main cases |
|---|---:|---|---|
| [FB.json](../../examples/phenotype-proposal/FB.json) | 5 | phenotype_agm (5) | AGM identifiers beginning FB:preview-genotype are provisional dependency keys, not published FBgo IDs. Genotype symbol and allele composition are preserved for conversion review. No genetic-interaction comparison is exported as a phenotype. FBcv terms are retained individually; FBdv timing is separate. |
| [MGI.json](../../examples/phenotype-proposal/MGI.json) | 15 | phenotype_agm (9), phenotype_gene (6) | Nine genotype-reference-term assertions and six source-derived gene assertions with original genotype/annotation provenance; the normal qualifier is not negation. NA is retained without choosing pooled versus unknown sex. Preferred MP accessions selected from acc_accession. Proposed internal annotation IDs are not existing public MGI annotation IDs. |
| [RGD.json](../../examples/phenotype-proposal/RGD.json) | 15 | phenotype_population (2), phenotype_experiment (2), quantitative_phenotype_observation (2), phenotype_gene (3), quantitative_trait_locus (3), phenotype_locus_annotation (3) | Two PhenoMiner summaries with first three individual observations each (deliberate subset; sample_size is the full source cohort, not the displayed subset). No mean label inferred. Three traditional QTLs retain flanking/peak markers, LOD and associated study strains; no causal allele is invented. RGD is a reduced analysis copy; supporting coverage limits apply. |
| [SGD.json](../../examples/phenotype-proposal/SGD.json) | 46 | phenotype_experiment (23), phenotype_gene (23) | 23 annotations: one no-condition assertion, one temperature group and 21 independent complete chemical groups. Taxonomy-to-AGM conversion remains a dependency; the numeric source taxonomy_id is retained, not mislabeled as an NCBI taxon. |
| [WB.json](../../examples/phenotype-proposal/WB.json) | 30 | phenotype_perturbation (7), phenotype_perturbation_annotation (23) | Bounded WS298 RNAi examples split by phenotype and negation. Original Phenotype_info stanza text remains with each assertion. Only the explicitly curator-interpreted WBRNAi00000002 penetrance pair is normalized. Other Quantity pairs are not assumed to be penetrance. Preview identifiers are proposed internal keys; source WBRNAi IDs remain traceable. |
| [XB.json](../../examples/phenotype-proposal/XB.json) | 8 | phenotype_experiment (4), phenotype_experiment_annotation (4) | Paper-scoped curxpx records are experimental subjects, not persistent AGMs. Database dbxref resolves IDs where denormalized accessions are null. Expression phenotypes stay in phenotype assertions. Original decomposition rows remain for curator review of expression relation orientation and statement reuse. |
| [ZFIN.json](../../examples/phenotype-proposal/ZFIN.json) | 17 | phenotype_experiment (8), phenotype_agm (9) | Fish identifiers refer to AGMs. Figure support is retained, including Table 1; image existence is not assumed. Entity superterm/subterm composition is preserved in source properties until relation direction is confirmed. Normal remains a qualifier, not negation. |

## Using the files

The small samples bundle related ingest sets to make the relationships inspectable. A real loader must resolve dependencies; JSON key order does not determine load order. The standard production recommendation is separate large annotation loads for every MOD, with common dependencies first.

All `preview-` IDs are proposed export identities. FB preview genotype IDs are unresolved AGM dependencies; they are not published FBgo identifiers. RGD preview QTL IDs retain the original RGD locus in source identifiers. Other external references, genes, AGMs, reagents, terms and agents must exist or be loaded separately. Schema validation does not check that they exist in the persistent store. No sample should be submitted as a production snapshot, because cleanup could remove records absent from these deliberately small files.

The [provenance sidecar](../../examples/phenotype-proposal/provenance.json) distinguishes source facts, transformations and unresolved mappings. [TEST.json](../../examples/phenotype-proposal/TEST.json) is a separate synthetic testing fixture, not MOD evidence.

## Validation

Generated JSON Schema validates all seven MOD files and the synthetic fixture. Additional checks cover bound ordering, numerator/denominator consistency, vocabulary membership, empty lists, singular/plural qualifier conflicts and duplicate submitted IDs. Negative tests exercise missing identities, conflicting identities, missing experimental subjects, empty evidence, invalid sample sizes/probabilities and incomplete relational expressions. Repository fixtures test backward compatibility.

Field coverage is reported separately. A valid file is not evidence that every field is populated, every identifier resolves or every scientific interpretation is settled.
