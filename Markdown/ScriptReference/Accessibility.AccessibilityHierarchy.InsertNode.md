---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.InsertNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.InsertNode.html"
source_sha256: 3cf77f082fdfe0c291ca4bfded4b518732de1cf1644f1606e55f3f39e6c15680
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).InsertNode

## Declaration

```csharp
public Accessibility.AccessibilityNode InsertNode(int childIndex,
string label,
Accessibility.AccessibilityNode parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| childIndex | A zero-based index which provides the position of the new node in the parent's child list or in the list of root nodes if the node should be a root. If the index is invalid, then the node is added to the end of the parent's child list. |
| label | A label that succinctly describes the node. |
| parent | The parent of the new node, or `null` if you want the node to be at the root level. |

### Returns

**AccessibilityNode**
The node created and inserted into the accessibility hierarchy.

### Description

Creates a new [AccessibilityNode](Accessibility.AccessibilityNode.md) with the given label and inserts it at the given index in the
hierarchy, under the given parent.
