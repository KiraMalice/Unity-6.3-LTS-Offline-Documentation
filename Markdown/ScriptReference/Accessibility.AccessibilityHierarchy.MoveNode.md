---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.MoveNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.MoveNode.html"
source_sha256: 00d4095ccfe94dd5ff357e7d9f1183440461b71ec0e2f60c96f915cd1beaed59
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).MoveNode

## Declaration

```csharp
public bool MoveNode(Accessibility.AccessibilityNode node,
Accessibility.AccessibilityNode newParent,
int newChildIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The node to move. |
| newParent | The new parent of the node, or `null` if the node should be placed at the root level. |
| newChildIndex | An optional zero-based index which provides the position of the moved node in the new parent's child list or in the list of root nodes if the node should be a root. If the index is not provided or is invalid, then the node is moved at the end of the new parent's child list. |

### Returns

**bool**
`true` if the node was successfully moved and `false` otherwise.

### Description

Moves the node elsewhere in the accessibility hierarchy. For example, under a different parent or at a
different position in the parent's child list.

**Warning**: When this hierarchy is the [AssistiveSupport.activeHierarchy](Accessibility.AssistiveSupport-activeHierarchy.md), this method has a
non-trivial cost on the following platforms:

- **iOS**: Moving a node has a high cost that scales with the size of the subtree being moved. Avoid calling this method frequently in performance-sensitive code.
- **macOS**: Moving a node has a moderate cost. Calling this method frequently can affect performance.

Moving a node in an inactive hierarchy has no native cost.
