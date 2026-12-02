# Review of the automated comments on PR #350

Assessment: December 2, 2026. Reviewed the [GitHub Actions comment](https://github.com/alliance-genome/agr_curation_schema/pull/350#issuecomment-7347774306) against the current branch, not only the initial proposal. The comment predates authored commit b1dc0bb, which already corrected several findings.

## Assertions

| Review point | Assessment and disposition |
|---|---|
| Image/ImagePane entity and DTO relationship names differ | Valid on the initial commit; already fixed in b1dc0bb. Image and Movie use related_figure / related_figure_identifier, Image uses cropped_from / cropped_from_identifier, and ImagePane uses from_image / from_image_identifier. Unused alias slots were removed. |
| MediaFile and DTO have incompatible parents | Valid on the initial commit; already fixed in b1dc0bb. Both now use SubmittedObject / SubmittedObjectDTO. MediaFile inherits curie, provider, provider cross-reference and notes. Legacy File remains separate for old fixed file slots. The original comment's claim that notes had no entity home was too broad: related_notes was already explicitly present, but the hierarchy mismatch was real. |
| Duplicate inherited label/secondary identifiers | Valid cleanup; already removed in b1dc0bb. Relevant slot_usage overrides remain intentional. |
| Placeholder field descriptions | Valid; definitions were expanded in b1dc0bb to explain source scope, units, purpose and limits. |
| Copied relationship/identifier descriptions | Valid; each relationship now describes its actual target and semantics. Attribution identifiers and specimen sex have distinct definitions. |
| YAML formatting obscures the diff | Valid. This follow-up restores indented lists, separates definitions without blank lines between every prefix, and uses readable folded descriptions. The legacy File definition is restored. The substantive hierarchy expansion still necessarily changes much of image.yaml. |

## Modeling questions

| Question | Decision |
|---|---|
| Should Figure, Image and ImagePane have provider/source identity? | Yes, as an explicit model proposal. MGI stub versus PIX identity and independently identifiable panes/crops require a distinction from file identity. This does not claim approval of any implementation or migration. |
| Is optional Image.related_figure intentional on the entity? | Yes. The source inventory includes standalone ZFIN images. Requiring a publication Figure would force invented records; optionality is not merely a DTO relaxation. |
| Should curation categories be runtime vocabularies? | Yes. This follow-up replaces five enums with VocabularyTerm entity fields and matching *_name DTO fields: figure kind, collection kind, attribution role, evidence role and depiction relation. Candidate terms remain explicitly listed in the proposal. Technical coordinate/availability/permission/rendition states retain enums. |
| Should anatomy/stage/component ranges be narrower? | Valid; already refined in b1dc0bb. Anatomy uses AnatomicalTerm, developmental bounds use StageTerm, and cellular component uses GOTerm with a documented cellular_component aspect constraint. The general depicted-term target remains OntologyTerm because it deliberately covers several term domains. No nonexistent GO-CC-specific class is invented. |
| Should MediaEntityAssociation inherit Association? | Retain SubmittedObject for independently submitted provider-owned identity. Its media subject, entity-or-term target, relation and provenance are explicitly modeled. The existing Association parent imposes a different generic relation contract and supplies no source identity. The current proposal does not assume Java base-table behavior; inheritance can be revisited in model review without changing the scientific relationship. |
| Why require one source identifier on the new DTOs? | Retain the rule for independently referenceable media records. It implements the stated SubmittedObject identity convention without changing unrelated domains. The internal-required precondition intentionally makes the generated conditional rule apply to every valid DTO; earlier generation without that precondition produced an ineffective then-only rule. Nonempty/provider-qualified identity and reference resolution remain explicit semantic requirements. Unknown public identity may use a stable provider-qualified internal key; do not invent IDs from mutable labels or coordinates. |
| Have Java/persistence or FMS/loader owners approved implementation? | Outside this task by Chris Grove's instruction. Their implementation approval is not asserted and is not treated as a LinkML-model validation requirement. The proposal documents the intended submission fields and source semantics. |

## Validation

The full registered fixture suite is rechecked against a regenerated temporary closed Ingest JSON Schema. New negative fixtures reject an array in a vocabulary-name field and entity-side vocabulary spelling in a DTO. Existing media fixtures now use the matching *_name fields. Effective entity/DTO ranges are checked separately. Runtime vocabulary membership is intentionally not asserted by JSON Schema validation.
