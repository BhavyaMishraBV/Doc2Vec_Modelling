## SNOMED CT Navigator (Java)

Honors course project. A command-line tool that explores the SNOMED CT medical terminology: enter a concept ID, and it returns the concept's name, its active parents, its active children, and its lateral relationships grouped by role group.

Input data (not included). SNOMED CT is licensed. Download an RF2 Snapshot release (free for US users via NLM/UMLS) and place Concept, Description, and Relationship files in the data folder.

How it works.

1. Check the concept exists and is active.
2. Look up its fully specified name.
3. Parents: scan relationships where it is the source and the type is "is a".
4. Children: same scan where it is the destination.
5. Lateral relationships: all other active relationships, grouped by role group.

What this led to? Walking the hierarchy by hand showed how disease concepts relate. That raised the question of whether a language model could find those relationships from text alone, which became Stage 2.
