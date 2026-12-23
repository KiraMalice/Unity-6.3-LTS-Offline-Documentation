---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup.SetBoundingSpheres.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup.SetBoundingSpheres.html"
source_sha256: 0b0890ccc3f4d0d1f7ed40b3b6668fddc03a43f3a1d3701b4583511c31f3929e
---

# [CullingGroup](CullingGroup.md).SetBoundingSpheres

## Declaration

```csharp
public void SetBoundingSpheres(BoundingSphere[] array);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The [BoundingSphere](BoundingSphere.md)s to cull. |

### Description

Sets the array of bounding sphere definitions that the CullingGroup should compute culling for.

Note that the provided array is simply referenced, not copied; therefore you can simply modify the data in the array on successive frames without calling SetBoundingSpheres again each time.
