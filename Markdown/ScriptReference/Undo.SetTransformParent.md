---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.SetTransformParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.SetTransformParent.html"
source_sha256: 50f27d1a0ed1686517ef6664a36e6171b5778178f2f66ac11e4f897e50038069
---

# [Undo](Undo.md).SetTransformParent

## Declaration

```csharp
public static void SetTransformParent(Transform transform,
Transform newParent,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The Transform component whose parent is to be changed. |
| newParent | The parent Transform to be assigned. |
| name | The name of this action, to be stored in the Undo history buffer. |

### Description

Sets the parent of transform to the new parent and records an undo operation.

This is equivalent to calling transform.parent = newParent, but it additionally records the undo operation.
