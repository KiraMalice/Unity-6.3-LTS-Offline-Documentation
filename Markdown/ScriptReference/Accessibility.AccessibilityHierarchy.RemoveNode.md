---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.RemoveNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.RemoveNode.html"
source_sha256: 31219c5ce789f46031fc5753b8a3785f2e7f2e880c3c90f0be8ba98bfa993c97
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).RemoveNode

## Declaration

```csharp
public void RemoveNode(Accessibility.AccessibilityNode node,
bool removeChildren);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The node to remove. |
| removeChildren | `true` if the node's descendants should also be removed, or `false` if they should be moved under the node's parent. Defaults to `true`. |

### Description

Removes the node from the accessibility hierarchy and removes or re-parents its descendants.

**Warning**: When this hierarchy is the [AssistiveSupport.activeHierarchy](Accessibility.AssistiveSupport-activeHierarchy.md), this method has a
non-trivial cost on the following platforms:

- **iOS**: Removing a node has a high cost that scales with the size of the affected subtree. Avoid calling this method frequently in performance-sensitive code.
- **macOS**: Removing a node has a moderate cost that scales with the size of the affected subtree. Calling this method frequently can affect performance.

Removing a node from an inactive hierarchy has no native cost.
