---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.TryGetNodeAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.TryGetNodeAt.html"
source_sha256: 70014330596edd158b501eef69b5194c8b05c8491d947e28f0f2c76d452dab7c
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).TryGetNodeAt

## Declaration

```csharp
public bool TryGetNodeAt(float horizontalPosition,
float verticalPosition,
out Accessibility.AccessibilityNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| horizontalPosition | The horizontal position on the screen. |
| verticalPosition | The vertical position on the screen. |
| node | The node found at the given screen coordinates, or `null` if there is no node at that position. |

### Returns

**bool**
`true` if the node is found and `false` otherwise.

### Description

Tries to retrieve the [AccessibilityNode](Accessibility.AccessibilityNode.md) at the given screen coordinates.
