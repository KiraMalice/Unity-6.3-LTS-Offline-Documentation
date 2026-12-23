---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.ComputeDetailInstanceTransforms.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.ComputeDetailInstanceTransforms.html"
source_sha256: faa901c59875e3f28405b33c700372801f00efa360ed40cfcdc6aad0408bf5fc
---

# [TerrainData](TerrainData.md).ComputeDetailInstanceTransforms

## Declaration

```csharp
public DetailInstanceTransform[] ComputeDetailInstanceTransforms(int patchX,
int patchY,
int layer,
float density,
out Bounds bounds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| patchX | The x index of the patch. |
| patchY | The y index of the patch. |
| layer | The prototype index. |
| density | The density setting of the detail. |
| bounds | Returns the bounds of the detail objects. |

### Description

This function computes and returns an array of detail object transforms for the specified patch and the specified prototype. You can use this function to retrieve the exact same transform data the Unity engine uses for detail rendering.

Additional resources: [DetailInstanceTransform](DetailInstanceTransform.md).
