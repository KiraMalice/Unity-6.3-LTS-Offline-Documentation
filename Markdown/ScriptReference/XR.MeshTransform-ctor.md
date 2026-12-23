---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshTransform-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshTransform-ctor.html"
source_sha256: 0317cf1f35f7a4db1f0c01b9b9839d33347a615493f9f44ab8472589618a3c32
---

# MeshTransform Constructor

## Declaration

```csharp
public MeshTransform(ref XR.MeshId meshId,
ulong timestamp,
ref Vector3 position,
ref Quaternion rotation,
ref Vector3 scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| meshId | The identifier of the mesh. |
| timestamp | The timestamp for the mesh's transform. Larger values indicate newer transforms. |
| position | The position of the mesh relative to the session origin. |
| rotation | The rotation of the mesh relative to the session origin. |
| scale | The scale of the mesh relative to the session origin. |

### Description

Creates a new [MeshTransform](XR.MeshTransform.md).
