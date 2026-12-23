---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.DestroyObjectImmediate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.DestroyObjectImmediate.html"
source_sha256: 67ad64f28f06d8c945cf57d7b4b4ba332ada17162943423bc76d318267026b43
---

# [Undo](Undo.md).DestroyObjectImmediate

## Declaration

```csharp
public static void DestroyObjectImmediate(Object objectToUndo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectToUndo | The object that will be destroyed. |

### Description

Destroys the object and records an undo operation so that it can be recreated.

Destroys the object with the same behaviour as DestroyImmediate (objectToUndo, true); Also stores all destroyed objects in the undo buffer so that they can be fully recreated.
