# Hierarchical Alphabetic ID Convention

**Status:** Proposed convention recorded from the owner's instruction.  
**Applies to:** IRIS × OpenAI knowledge-tree node identity.  
**Position:** Pre-root control.

## Purpose

Generate short, readable, deterministic IDs from a node's position in the tree. The generator runs before root or child registration. It is not itself a root, house, node, or data layer.

## ID format

| Position | Format | Examples |
|---|---|---|
| Root | One uppercase English letter | `A`, `B`, `C` |
| Second level | Two uppercase letters | `AA`, `AB`, `AC`; under root `B`: `BA`, `BB` |
| Third level | Three uppercase letters | `AAA`, `AAB`, `AAC` |

Each child inherits its parent's alphabetic prefix and adds one letter. Sibling IDs advance alphabetically.

## Numeric overflow

Use alphabetic suffixes first. When all 26 suffixes (`A` through `Z`) within the same sibling group have been consumed, append a numeric suffix to the depth-shaped alphabetic ID:

- Root overflow: `A1`, `A2`
- Second-level overflow: `AA1`, `AA2`
- Third-level overflow: `AAA1`, `AAA2`

Do not use numeric suffixes before the alphabetic sequence is exhausted.

## Invariants

1. Every node has one stable ID, unique across the complete tree.
2. An existing ID is never reassigned to another node.
3. A node's ID is based on its tree position at creation; moving a node requires an explicit migration and relationship update, not silent renumbering.
4. Relationship edges reference existing node IDs. Edges are stored separately and do not create nodes.
5. The generator is a pre-root control and does not count as a root or data layer.
6. Do not use random IDs, UUIDs, timestamps, or unnecessarily long compound identifiers for this tree convention.

## Current tree application

The current architecture tree has 15 roots, so root IDs are `A` through `O`. Child and grandchild IDs follow the two-letter and three-letter formats. The machine-readable mapping and relationship references are maintained in [architecture-tree.json](../../architecture/iris-openai/architecture-tree.json).

## Change control

This is a documented proposed convention derived from the owner's instruction. It must be treated as the package's current working rule, while runtime adoption remains unverified until the IRIS runtime or registry is inspected and updated with evidence.
