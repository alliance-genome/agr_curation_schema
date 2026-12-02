# Figures, images and movies: proposed LinkML model

Proposal dated December 2, 2026. This is a model and submission-contract proposal, not an approved model or a curation-software implementation plan. It builds on merged main `bd50dbff06e282ee743612e9f09ce5a524367d84`, retaining existing Figure, Image, ImagePane, File, allele-image and expression-pane concepts. The initial October proposal is superseded by this complete schema branch and its Ingest DTOs.

## Main recommendation

Keep publication figures, scientific media identities, individual files and annotated regions separate. An image can exist without an available file or known dimensions. A crop with its own source identifier is an Image related by cropped_from; a pane is a region of an Image. A movie is not its poster still. Missing coordinates, uncertain grouping or unavailable files must not cause invented objects or biological assertions.

```text
SubmittedObject
  MediaObject (abstract)
    Figure
    MediaAsset (abstract)
      Image
      Movie
    ImagePane
    MovieSegment
    MediaCollection
SubmittedObject
  MediaFile (provider-identified file/version)
SubmittedObject
  MediaEntityAssociation (depiction/illustration, not annotation evidence)
```

MediaFile and its DTO use SubmittedObject / SubmittedObjectDTO for matching source/provider identity. Legacy File and the fixed Image file slots remain available for compatibility; new file usages reference MediaFile. All independently submitted media records have entity and DTO forms. New DTOs require exactly one public primary_external_id or provider-qualified mod_internal_id, in addition to the inherited data provider. Do not use a filename, label, URL or checksum as a replacement for a stable scientific source identity.

## Records and relationships

| Class | Meaning and principal relationships |
|---|---|
| Figure | A figure, table or explicitly identified publication part. Requires a reference. Optional parent Figure and kind retain hierarchy; label/caption are not identity. |
| Image | Stable image/stub identity; optional related Figure, crop parent, thumbnail Image and file usages. A separately identified thumbnail (MGI) remains an Image; generated thumbnails (WormBase) are file usages. |
| ImagePane | Named or unnamed region of exactly one Image. Optional rectangle, scope and exact coordinate-file reference. No coordinates does not mean whole image. |
| Movie | Moving-image identity with optional poster Image, Figure, duration/frame rate/frame count and multiple playback files. A poster is not a movie identifier. |
| MovieSegment | Part of one Movie; optional time bounds or source label. Times are seconds. Unknown boundaries remain absent. |
| MediaFile | Source file/version (e.g. MGI PIX), optional source locator/download or landing URL, MIME/format, checksum algorithm/value, retrieval time, dimensions, availability and scoped rights. A source filename alone is retained without inventing a URL. |
| MediaCollection | A source-defined gallery, optical/time/image series or expression/phenotype evidence group. Membership preserves optional order, time, depth and labels. Never infer order from database row order. |
| MediaEntityAssociation | A typed link from any MediaObject to one BiologicalEntity OR OntologyTerm, with depicts/illustrates/associated_with relation and references. Supports MGI allele/genotype and FlyBase illustrative links without claiming annotation evidence. |

Owned supporting objects have no independent ingest sets:

- MediaFileUsage: file identity plus rendition role.
- MediaCollectionMember: media identity plus source order/time/depth/label.
- MediaAttribution: role, credited name, optional source identifier, statement and references. Credit does not grant permission.
- MediaRights: permission status, uses, grantee, scope, license, source statement and optional explicitly asserted inheritance from another media object.
- MediaDepictionContext: source-scoped anatomy, cellular component, developmental interval, taxon/sex and original text. This is descriptive context, not an inferred biological result.
- MediaSourceContext: stable source experiment/analysis identifier, original class, relation and provenance. Preserves WB Expr_pattern/RNAi and Xenbase analysis traceability when no exact Alliance object mapping is agreed.
- MediaEvidence: exact media target and/or a reference plus a literal figure/table locator, owned by an annotation or experiment.

## Expression and phenotype evidence

Add `media_evidence` to ExpressionExperiment, ExpressionAnnotation and PhenotypeAnnotation, with corresponding `media_evidence_dtos` on GeneExpressionExperimentDTO, GeneExpressionAnnotationDTO and PhenotypeAnnotationDTO. Phenotype subclasses inherit this field. Owned evidence avoids requiring a separately minted identifier for every expression annotation before submission.

An evidence entry references a Figure, Image, ImagePane, Movie, MovieSegment or MediaCollection through the typed MediaObject range. Alternatively, a reference plus an original locator such as “fig.6, Table 4” preserves text-only evidence without a fabricated Figure or rectangle. Both target and locator may be supplied when they describe the same evidence. The role distinguishes supports_annotation from illustrates_experiment; select the owner/role to match the source meaning.

Existing related_figures / related_figure_identifiers, expression_annotation_image_associations and AlleleImageAssociation are preserved for compatibility. New evidence must not be duplicated into both legacy and new paths. A general allele/genotype depiction does not automatically support a particular phenotype annotation. An experiment-level movie link does not become direct evidence for every result of that experiment.

## Source-to-model decisions

| MOD | Observed/source-confirmed content | Proposed mapping and remaining limitation |
|---|---|---|
| FlyBase | Collection-specific website metadata; selected Chado pointers; images illustrate objects rather than curated statements. Graphical abstracts excluded. | Image + files/attribution/rights, MediaEntityAssociation to biological subjects; MediaSourceContext for collection/analysis identities. No fabricated expression/phenotype evidence links. Website metadata delivery and per-image permission remain open. |
| SGD | File records, motif logos, alignment images and external microscopy collections; community image/movie content is outside the complete SQL inventory. | Files and identifiable Image/Movie records where supported; collection landing URLs stay landing URLs. Source group identity and submission scope need curator confirmation. |
| MGI | Image stubs, optional PIX JPGs, named/unnamed panes, directional full-size-to-thumbnail links, pane-level expression results, allele/genotype associations. | Preserve MGI Image identity, PIX MediaFile identity, pane ImagePane identity; annotation evidence targets the pane. December feedback requires molecular-to-allele and phenotype-image-to-allele/genotype depiction links. Coordinate frame and unnamed phenotype-pane semantics still need confirmation. |
| RGD | Protein-structure viewing links and strain/QTL image fields; reduced analysis export. | Retain known resource links and biological subject associations. Do not infer a downloadable movie or stable scientific movie identity from a viewer URL. Ownership and broader source inventory remain open. |
| Xenbase | Image plus native/standard/supplemental/thumbnail representations; attribution roles; biomedia experiment context; text panel locators. | Files have source roles. Supplemental is original-dimension JPG; native preserves formats; standard is resized to about 500 px. Article movies are represented by screen captures, which remain Images unless an actual movie identity/source is supplied. Preserve literal panel locators and attribution roles. |
| ZFIN | Figures, images, playback rows with stills, developmental ranges, optical series and grouped expression/phenotype figure evidence. | Figure, Image, Movie/files, descriptive contexts and MediaCollection. Shared still does not prove movie equivalence; grouping/identity and optical-series interpretation remain open. |
| WormBase | Whole figures and crops each have WBPicture IDs; generated thumbnails; WBMovie identities; crop-local captions/context; Expr_pattern and RNAi links. | Crops remain Images with cropped_from and no fabricated coordinates. Retain source-confirmed credit/permission inheritance. Explicit experiment/annotation evidence or source experiment context preserves traceability. Do not create direct movie-to-phenotype evidence or export excluded WBProcess links. |

## Latest feedback incorporated

The live review export contains 22 comments and 32 revisions at assessment. All prior source decisions are retained. New comments #168–172 add:

- Monika Tomczuk: MGI molecular images must be traceable to the allele; phenotype images to allele(s) and genotype. Typed entity links support both, independently of annotation evidence.
- Malcom/Malcolm Fisher: Xenbase article movies are stored as XB-IMG screen captures, not movie biomedia. Zero exported movie rows must not be described as evidence of omitted movie imports.
- Xenbase supplemental images are JPG at original dimensions/resolution; native files can be TIF/GIF; standard images are resized to a maximum dimension of about 500 px. This resolves the proposed rendition role, not byte-for-byte equality or permissions.
- Xenbase recommends keeping multi-figure/table panel locators as plain text while confirming the exact context. Preserve those locators; the backend interpretation remains partial.

## Identity, coordinates and file lifecycle

MGI stub identity survives JPG replacement; the PIX file identity changes and pane geometry is cleared/reassigned. Preserve the old file identity in provenance rather than reattaching old coordinates to replacement pixels. Coordinate origin, zero/one-based indexing and units are explicit and have no implicit default. Source-native descriptions and unknown values are permitted. A coordinate_file must belong to the pane's image (or the crop's source image) when supplied. Coordinate bounds and positive area require semantic validation; do not silently clip or rescale.

WormBase crops need no rectangle. MGI stubs need no file. ZFIN images need no Figure when the source has none. Unavailable links and withheld files are states, not reasons to delete scientific records. Files with different content need distinct source version identities when possible; FlyBase's replace-in-place SVG filenames carry no invented source revision. An Alliance retrieval timestamp/checksum may describe an actual retrieval, never a guessed one.

## Credit, rights and display scope

Rights can be scoped to a scientific record or an individual file. Preserve license identifiers/URLs, permission wording, grantee and permitted uses; unknown remains unknown. A FlyBase-wide data license is not automatically a license for reproduced images, and permission to a MOD does not establish permission to Alliance. A WormBase crop may assert inherited permission only because the source owner confirmed it. Credits/acknowledgments are separate from permissions. `media_label_visibility` preserves curator-only versus public label intent; it is not a substitute for rights.

No blanket license, file-transfer policy or permission inference is proposed. These remain decisions of the media working group and source owners.

## Submission contract

Use eight standard, separate file types across every MOD: figure_ingest_set, image_ingest_set, image_pane_ingest_set, movie_ingest_set, movie_segment_ingest_set, media_file_ingest_set, media_collection_ingest_set and media_entity_association_ingest_set. Supporting records stay inline. Biological evidence stays with its owning annotation/experiment submission. No MOD-specific bundling policy is introduced.

Create/resolve references and biological targets; resolve media/file identities; then resolve parent/crop/poster/thumbnail/membership links and region references; attach annotation/experiment evidence afterwards. Cross-linked source records may require coordinated reference resolution. This describes model dependencies, not an implementation plan.

New DTO identifier aliases map explicitly: ImageDTO.related_figure_identifier → Image.related_figure; cropped_from_identifier → Image.cropped_from; ImagePaneDTO.from_image_identifier → ImagePane.from_image. Movie uses the same related_figure pair. Other media-prefixed identifier slots map to the correspondingly named typed entity slot. File and pane source identities must not be synthesized from mutable captions or coordinates.

## Validation and remaining decisions

The proposal has valid/invalid Ingest examples for all eight sets, stubs without files, unnamed panes, crops without coordinates, multiple movie files, grouped evidence, depiction targets and inline expression/phenotype evidence. Structural checks cover provider/identity requirements, missing figure references, missing pane/movie parents, invalid dimensions/durations/roles, ambiguous depiction target alternatives and evidence without a target or text locator. The class-rule preconditions explicitly trigger these checks in generated JSON Schema.

Cross-record validation must also check typed identifier resolution, no self/cyclic figure/crop/collection relations, coordinate ownership/bounds, time end >= start and movie bounds, and source ownership on updates. These are semantic requirements beyond JSON Schema; they are documented, not claimed to be enforced by the schema.

Open decisions do not prevent this baseline proposal: MGI coordinate convention/pane key and exact phenotype-pane usage; ZFIN movie grouping and series meaning; SGD/RGD source scope and stable resource identity; Xenbase multi-locator context; delivery/rights inventories and supported runtime identity namespaces. Binary files, playback, source-file completeness and licenses were not audited. No Java/curation implementation assessment is included.

## Scope of structural decisions

The hierarchy changes are deliberate LinkML proposals: images/figures/panes need provider-qualified source identity, and image-to-figure optionality is needed for standalone ZFIN images and source stubs. No software-team approval or implementation is claimed. MediaEntityAssociation uses SubmittedObject to retain independently submitted provider-owned association identity; it does not inherit the existing generic Association relation contract. This choice is open to model review.

Enums retain the proposed exchange meanings for technical rendition roles, rights states, coordinate conventions and other fixed exchange states. Figure kinds, collection kinds, attribution roles and evidence/depiction relations instead use runtime VocabularyTerm fields with matching *_name DTO fields. Candidate lists below are starting proposals, not approved or closed vocabularies. Free-text view/method/orientation/sex/depth-unit values preserve source wording pending shared vocabulary mapping. Anatomy and developmental ranges use AnatomicalTerm and StageTerm; cellular components use GOTerm with the cellular_component aspect constraint. General depicted terms remain OntologyTerm because their domain can vary.

DTO identity rules enforce one submitted identifier field structurally. Identifiers must also be nonempty, provider-qualified and resolvable under the source contract; null/blank identifiers, cycles, references and cross-field geometry need semantic validation. Shared SubmittedObject conventions are not changed for unrelated domains.


## Extensible curation vocabularies

These entity fields reference VocabularyTerm; their DTO counterparts submit one string name.
Accepted term membership belongs to the corresponding vocabulary, not to a hardcoded JSON Schema enum.
Free-text method/view/orientation/sex/unit fields continue to preserve source wording rather than claiming
that cross-MOD term mappings have already been approved.

| Entity field | DTO field | Proposed vocabulary |
|---|---|---|
| `media_figure_kind` | `media_figure_kind_name` | Media Figure Kind |
| `media_collection_kind` | `media_collection_kind_name` | Media Collection Kind |
| `media_attribution_role` | `media_attribution_role_name` | Media Attribution Role |
| `media_evidence_role` | `media_evidence_role_name` | Media Evidence Role |
| `media_depiction_relation` | `media_depiction_relation_name` | Media Depiction Relation |

### Media Figure Kind — candidate terms

- `figure`
- `table`
- `supplementary_figure`
- `supplementary_table`
- `figure_part`
- `other`

### Media Collection Kind — candidate terms

- `optical_series`
- `time_series`
- `image_series`
- `expression_evidence_group`
- `phenotype_evidence_group`
- `gallery`
- `other`

### Media Attribution Role — candidate terms

- `creator`
- `contributor`
- `copyright_holder`
- `publisher`
- `source`
- `acknowledgment`

### Media Evidence Role — candidate terms

- `supports_annotation`
- `illustrates_experiment`

### Media Depiction Relation — candidate terms

- `depicts`
- `illustrates`
- `associated_with`
