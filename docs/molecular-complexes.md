# Molecular complexes: baseline model proposal

Assessment: November 30, 2026. Base: Alliance main and release v2.21.0,
`ec6ac05e663883aed66d42ff68709b50de840ac3`. This proposal extends the merged
BiologicalEntitySet foundation from PR #334. It does not implement curation
software, a Portal synchronizer, or a production loader.

## Recommendation

Retain **ProteinComplex** as the compatibility class name for a molecular
assembly, including integral RNA, DNA and small molecules. Add a complete DTO
and separate component-association ingest. Keep organizing **ComplexFamily**
records and alternative **ComplexMoleculeSet** records distinct from assemblies.
ProteinComplex now lives in molecularComplex.yaml so its domain fields resolve together. The model carries the names, descriptions, notes, references and gene-identified
components requested by FlyBase for the first useful public release.

This is a baseline for implementation and curator review. It preserves source
meaning without requiring every MOD to curate Portal's level of detail. No
MOD is required to invent stoichiometry, protein isoforms, taxa or evidence.

## Evidence across the MODs

Read-only queries against the installed snapshots were rerun November 30.
Source data remain unchanged. Full queries and source-specific limitations are
published in the [complex review](https://model-preview.alliancegenome.org/reviews/complexes/).
Counts describe these snapshots, not current production databases.

| MOD | Observed source | Consequence for the model |
| --- | --- | --- |
| FlyBase | FB2026_03 `grp` with positive FBcv:0003016 classification: 401 active groups; 331 have 2,415 direct gene memberships covering 1,585 genes; 70 lack direct members. 248 groups have current CPX links. | Following Steven Marygold's source-specific rule, represent 331 assemblies and retain 70 organizing families. Components may be identified through encoding genes. All groups have a current public full name; 402 current symbol rows across 401 groups need preferred-symbol handling. |
| SGD | July 2026 `nex.complexdbentity` has 634 unique CPX accessions. `complexbindingannotation` has 4,697 rows but 2,950 complex/interactor pairs. | Preserve molecular identity and separate binding features from participant occurrences. Do not count rows as copies. |
| MGI | `mgd.acc_accession` CPX references identify Annotation Evidence: 375 accession rows, 56 distinct accessions, 374 evidence objects. `voc_evidence.inferredfrom` and 21 `has_input` extension rows have different roles. | These references are evidence/annotation links, not an independent assembly catalog. Resolve external complexes without converting every gene GO annotation into membership. |
| RGD | Full supplied `owner_1.pathway_object_association` table contains 37 complex-type associations across 21 pathways, 34 distinct nonnull object IDs and one missing ID; no taxon or composition here. | Retain source pathway concepts; ingest an assembly only after stable identity and biological scope are established. A diagram label or ligand group is not enough. Other RGD datasets are filtered/sampled or structure-only. |
| WormBase | WS298 models have no dedicated complex class. 658 Interaction objects carry Reconstituted_complex; 64,828 are Physical. | Detection method does not establish an assembly identity or complete composition. Keep interaction/GO evidence in its own layer; consider a separately attributed Portal catalog. |
| Xenbase | Restored feature/type and database-registry inspection did not establish an independent complex catalog. | Do not invent assembly records from GO classes or polypeptide features. Export exclusions are unconfirmed; curator/external catalogs remain possible. |
| ZFIN | Restored marker/foreign-database inspection did not establish an independent complex catalog. GO annotations include complex terms. | A GO class and a species-specific assembly are different objects. Scrubbed-export exclusions are unconfirmed. |

SGD binding-row types are protein 4,205; small molecule 378; molecule set 59;
RNA subtypes 41; stable complex 13; DNA 1. These are **row counts**, not distinct
components. All rows carry strain taxon TAX:559292; retain
NCBITaxon:559292 rather than silently generalizing to yeast species 4932.
Stoichiometry is absent in 2,114 rows; known values range 1–60. There are 3,745
rows with binding partners and two with only one range endpoint. No populated
binding-row reference_id was found. Complex-level evidence and references must
not be presented as independently curated evidence for every binding feature.

SGD's `complex_alias` has 2,226 rows of mixed meaning: synonyms plus PDB, EMDB,
IntEnz and 30 GO-CAM links. Split by alias_type. Its 2,745 complex GO rows span
BP (1,031), CC (918) and MF (796); there are 1,089 complex-reference rows.
Keep systematic names separate from display names. Original sources include
IntAct, SGD, UniProt, MINT and PRO, distinct from the delivering organization.

**New detail:** SGD molecule-set `interactor.format_name` values can resemble
UniProt accessions (e.g. P0CX30 for rps23a_rps23b_yeast in CPX-1599), but
`type_id` identifies a molecule set. No explicit alternative-member table was
found among the interactor tables. Do not prefix such a value with UniProtKB
and treat it as one protein. Retain a provider-qualified interactor key for the
set and its source description; get enumerated alternatives from the authoritative
full-format record or SGD. The proposed set can remain unexpanded.

## Complex Portal comparison

The [official curation manual](https://github.com/Complex-Portal/complex-portal-documentation/blob/master/assets/Manual_Complexes_curation.pdf)
defines integral participants, distinguishes alternatives from assemblies, and
allows uncertain/ranged stoichiometry and explicit participant copies. Nucleic
acids are participants when integral; an enzyme substrate or an incidental
ligand is not automatically a component. The model preserves PSI-MI types and
roles, rather than replacing them with one generic membership label.

The [official download documentation](https://www.ebi.ac.uk/training/online/courses/complex-portal-quick-tour/getting-data-from-complex-portal/)
offers PSI-MI XML, tabular files and API JSON. Use a pinned full-format release
for an import requiring features and molecule-set definitions. A flattened
UniProt-only column loses alternatives, nesting and non-protein constituents.
The manual permits repeated copies with separate features; neither unrestricted
collapse by molecule ID nor blind summation of source rows is safe.

The current ComplexTab files retrieved November 30 (directory dates October 17,
2026) contain 147 worm, 277 fly, 6 zebrafish, 6 X. laevis, 753 mouse, 135 rat and
649 S288C yeast records. No exact `8364.tsv` file was available. These are counts
of particular species files, not claims that all possible records or predictions
have been downloaded. Current yeast files therefore differ from the 634-record
SGD snapshot. Record release/version and checksum; do not claim continuous sync.

In the [CPX-1015 API record](https://www.ebi.ac.uk/intact/complex-ws/complex/CPX-1015),
MET4 has two binding features but remains one participant. SGD similarly has four
binding rows for three molecules: MET4/P32389, MET28/P40573 and MET32/Q12041.
Its ECO:0005547 is an inference category, not proof of direct experimental
establishment. The real-data fixture preserves this distinction and leaves its
unknown stoichiometry absent.

## Classes and inheritance

| Class | Persistent parent | Submission / ownership |
| --- | --- | --- |
| ProteinComplex | BiologicalEntitySet | New ProteinComplexDTO; independent assembly record |
| ComplexFamily | BiologicalEntitySet | ComplexFamilyDTO; independent organizing record |
| ComplexMoleculeSet | SubmittedObject | ComplexMoleculeSetDTO; independent reusable set of alternatives |
| ComplexComponentAssociation | EvidenceAssociation | ComplexComponentAssociationDTO; separate assembly-to-participant occurrence with delivery provider and stable source ID |
| ComplexParticipantReference | AuditedObject | Owned reference / DTO on an association or molecule-set alternative; typed external identity, optional gene links and taxon |
| ComplexBindingFeature | AuditedObject | Owned feature / DTO on one occurrence; source ranges and linked feature keys |
| ComplexCurationEvidence | AuditedObject | Owned evidence / DTO on assembly, component, feature or GO assertion; original source, ECO codes and references |
| ComplexQualifiedCrossReference | AuditedObject | Owned qualified link / DTO; distinguishes identity, subset and other relations |
| ComplexGOAnnotation | AuditedObject | Owned GO assertion / DTO on the whole assembly; term, relation, negation and evidence |

ProteinComplex inherits full_name (required), optional symbol and taxon,
set synonyms with name annotations, GO summary lists, parent/related sets,
cross-references, secondary identifiers, provider, public/internal source ID,
notes, visibility, obsolescence and audit metadata. Its DTO inherits the
corresponding submission fields. **Descriptions use summary notes**; properties,
ligands, diseases or assembly descriptions retain separately typed notes and
references rather than being appended to the name. Runtime note-term subsets
must be configured before loading. The new dedicated systematic-name field
avoids overloading an untyped synonym.

The old `proteins` list remains for compatibility, but has no new ingest field.
It may only be a derived convenience view of identifiable proteins. Component
associations are authoritative; a legacy list must never erase richer composition.

`parent_sets` is classification, not physical nesting. Existing ProteinComplex
parents remain ProteinComplex for compatibility. A new `complex_family_memberships`
slot / `complex_family_identifiers` DTO field links assemblies to ComplexFamily;
family parents are families. A physical subcomplex is instead a component with
kind `complex`. `related_sets` remains the inherited cross-class nonhierarchical
relationship. A record receives one source-type dispatch, not duplicate records
with the same FBgg ID across FunctionalGeneSet, Pathway and ProteinComplex.

## Participant identity and composition

Proposed **Complex Participant Kind** terms, explicitly enumerated:

- `protein`: identified protein, isoform or processed chain.
- `protein_by_gene`: protein component known only through an encoding-gene ID.
- `rna`: RNA molecule, retaining the source PSI-MI subtype.
- `dna`: integral DNA participant.
- `small_molecule`: integral chemical participant, normally identified by ChEBI.
- `complex`: separately identified nested ProteinComplex.
- `molecule_set`: separately identified ComplexMoleculeSet of alternatives.

Every reference requires a qualified identifier and kind. A gene ID in
`protein_by_gene` does not assert that DNA is part of the assembly. Optional
encoding-gene links accompany exact molecular identity without replacing it.
External proteins, RNAs and chemicals need not first exist in local Protein,
Transcript or chemical tables; the loader validates namespace/type compatibility
and resolver policy. Nested assemblies and molecule sets must resolve locally.
Retain isoform/chain suffixes. For source objects without a public accession,
use a documented provider/object-qualified internal key, never a display label.

The proposed **Complex Component Association Relation** vocabulary contains:

- `has_component`: assembly subject, participant reference object.

Each association has a stable `complex_participant_key` within its source
assembly. One molecule can occur multiple times only when the source distinguishes
copies; each copy then has its own key. Repeated SGD feature rows normally become
multiple owned features, not new occurrences or added stoichiometry. Preserve
source annotation IDs in feature keys. Confirm ambiguous repetitions with SGD.

Stoichiometry uses optional positive integer minimum and maximum. Equal bounds
mean exact; unequal bounds mean a range; a single bound means only that bound is
known. Both absent means unknown. Portal's zero sentinel and SGD NULL become
absent bounds, with any source explanation retained. Do not turn unknown into
zero, one or the number of rows. Check min <= max in the loader. Do not sum
explicit-copy and aggregate representations together.

Features preserve source feature keys, type, name, range strings and linked
feature keys. A source range such as `?-120` remains uncertain. Coordinate
conversion is deferred until the reference sequence/version, base convention and
interval closure are known. This baseline does **not** claim a structured
PSI-MI feature-range round trip; keep the archived source record accessible.
A linked feature must resolve within the same assembly, including across
separate component associations.

## Evidence, annotations, taxa and identity reconciliation

Owned evidence statements retain original source plus reference/ECO pairing;
`data_provider` identifies the submitting authority. Keep multiple statements
when sources differ. Persistent PSI-MI/RO/feature relations use OntologyTerm references, and encoding links use Gene references; DTOs carry CURIEs/identifiers. Runtime vocabularies validate kind and relation names in the loader, rather than schema regexes. An unsupported kind such as `gene` must fail that vocabulary validation.

The inherited flat association evidence list is a reference-only form. When attributed statements are supplied, leave that flat list absent or equal to the deduplicated union of statement references; the statements remain authoritative. The association table requires explicit provider-scoped source-ID constraints and lifecycle handling; EvidenceAssociation inheritance does not implement them.

Source notes retain their own evidence through existing
note annotations. GO summary lists are navigational; a complex GO assertion
has its own subject context, relation, negation and evidence. Do not manufacture
an assertion from a bare source GO link: unknown relation/evidence stays absent.
GO annotation extensions and GO-CAM activity graphs remain in their own model
work; the baseline preserves links rather than asserting lossless graph support.

Taxon remains optional at set level under the merged foundation. Submit known
record taxon (including strain granularity); mixed assemblies can retain
participant taxa without falsely asserting one shared species. Portal's host–
pathogen record taxon convention is not a statement that every component has
that taxon. Missing taxon requires explicit review for public display, not an
invented value. FlyBase's NCBITaxon:7227 scope is already curator-confirmed.

Keep CPX, FBgg, SGD and IntAct identities and their qualifiers. FlyBase has
confirmed that its CPX links assert identity. Do not assume every link from every
source is identity. Version is not part of the stable lookup key. A change of
composition is an update or a distinct variant according to the source's policy,
not automatic identity determined from a sorted gene list.

**Recommended first rollout:** retain provider-owned source records and explicit
identity links. Do not enable two feeds to overwrite one CPX record. A later
Portal-led shared record needs an agreed owner, supplementary assertion ownership
and conflict policy. That decision remains open; the model does not enact it.
The example's CPX-primary/SGD-provider choice illustrates one eligible single
feed and is not approval for concurrent Portal and SGD authority.

## Submission files, dependencies and cleanup

Use the same four file types for every MOD, each with one ingest set:

1. `complex_family_ingest_set`: families; load shells before resolving family parents.
2. `complex_molecule_set_ingest_set`: alternative sets; create all shells before resolving nested sets.
3. `protein_complex_ingest_set`: assemblies; create all shells before resolving assembly hierarchy/related sets and family references.
4. `complex_component_association_ingest_set`: participant occurrences, evidence and owned features after assembly/set identities exist.

Nested set choices may themselves refer to assemblies. Therefore resolve all
entity cross-references in a second phase after **all three entity files** are
staged; file order alone cannot resolve every dependency. The fourth load also
resolves linked feature keys across the complete batch. Load provider/taxon/CV,
GO/ECO/MI terms and required reference records first. Reject cycles in physical
subcomplex containment, family hierarchy and alternative-set expansion.

An alternative is a coordinated four-file transaction with deferred references;
ordinary record-at-a-time validation is not sufficient for forward references.
The multi-set test fixture demonstrates the schema envelope, not a recommended
MOD-specific bundling exception. Do not bundle differently by MOD. If a file is
chunked, reconcile cleanup only after the complete declared provider/type batch
succeeds; a failed or partial import must not delete untouched records.

Require exactly one public source ID or provider-qualified internal ID for
submitted entities and associations. For associations without a source ID, use
provider + stable source assembly ID + stable participant occurrence key; never
AGRKB IDs, current symbols, stoichiometry, evidence text or input row positions.
Persist this mapping so minting AGRKB IDs cannot cause replacement churn.
Conflicting duplicate keys fail the load; equivalent duplicates are reported,
not silently summed. Ownership checks precede updates and cleanup. Withdrawals
use obsolete/history behavior agreed with the source; external absence alone
must not cascade-delete another provider's records.

## Validation and implementation boundaries

The proposal adds schema source, four Ingest roots and positive/negative fixtures.
Generated artifacts are left to CI. Targeted temporary JSON Schema validation
checks the actual inherited DTOs; it does not test a production loader.
`molecular_complex_test.json` uses observed SGD identities and unknown counts;
`molecular_complex_coverage_test.json` is explicitly synthetic coverage of all
participant kinds, an alternative set, a family, feature uncertainty and exact
stoichiometry. Both carry base version 2.21.0 for the schema test convention:
they require **this proposed extension**, not unmodified released v2.21.0.
A new release number is not assigned by this PR.

Negative fixtures cover missing name, missing occurrence key, unqualified
participant ID, missing participant kind, missing association provider and zero count.
Some existing CI jobs run only positive fixtures; the negative fixtures remain
registered for the repository's invalid-schema target and were checked locally.

The loader additionally must validate source identity exclusivity, registry
resolution, kind/identifier consistency, reference existence, min/max order,
linked-feature integrity, cycle prevention, cross-provider ownership and complete-
batch reconciliation. A syntactically valid JSON file does not establish these.
Curation software needs independent tables/editors for assemblies, families,
molecule sets and component associations, plus owned participant/evidence/feature/
GO/xref records. Public gene pages may derive complex membership from exact
encoding links or protein_by_gene assertions, displaying that distinction.

## Outstanding decisions for the first implementation

- **Alliance / MOD owners:** Portal-led canonical import versus separate source records;
  supplementary ownership, conflicting values, replacements and prediction scope.
- **FlyBase:** accept preservation of all 70 organizing families in ComplexFamily;
  select the preferred symbol where multiple current public symbols occur. The
  confirmed membership, descriptive-data and D. melanogaster requirements stay answered.
- **SGD:** authoritative alternatives for molecule sets; stable participant occurrence
  keys and repeat-row interpretation; binding coordinate convention and release/version mapping.
- **MGI:** confirm the interpretation/visibility of CPX evidence and extension references;
  identify any separate complex catalog and its owner.
- **RGD:** distinguish assemblies from diagram concepts, provide durable IDs and taxa,
  and identify any separate composition source.
- **WormBase, Xenbase, ZFIN:** identify any curator-maintained catalog outside the supplied
  models/exports, and agree responsibility for Portal-derived records and component alternatives.
- **Implementation owners:** register the two proposed vocabularies and note subsets;
  choose external namespace resolution, coordinated staging and stable duplicate checks.

These questions need not block agreement on the structural baseline. They do
limit which source records can be loaded automatically without losing meaning.
