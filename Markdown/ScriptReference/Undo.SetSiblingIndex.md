---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.SetSiblingIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.SetSiblingIndex.html"
source_sha256: 4d7ddd898e4f1f86dfee4d2191a53bb70847a7f60cdc9d6663e2f847755466b1
---

# [Undo](Undo.md).SetSiblingIndex

## Declaration

```csharp
public static void SetSiblingIndex(Transform transform,
int siblingIndex,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | Transform that will have its sibling index changed. |
| siblingIndex | New sibling index. |
| name | Undo operation name. |

### Description

Sets the sibling index of transform and records an undo operation.
