---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetTangents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetTangents.html"
source_sha256: 323f37593f82bd4bf8e2fab74e4b39a4a36352b88ec95c7f8fef16415c3328e5
---

# [Mesh](Mesh.md).GetTangents

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetTangents(List<Vector4> tangents);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tangents | A list of tangents to populate. |

### Description

Gets the tangents of the Mesh.

The tangent at each index corresponds to the vertex with the same index.  
  
Use this method instead of [tangents](Mesh-tangents.md) if you control the life cycle of the list passed in and you want to avoid allocating a new array with every access.  
  
Additional resources: [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) function.
