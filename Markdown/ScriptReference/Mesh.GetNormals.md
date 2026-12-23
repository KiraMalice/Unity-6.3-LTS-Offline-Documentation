---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetNormals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetNormals.html"
source_sha256: 8ef8fd499504569711274632f8b319be8114ff1d5e20a7cb14eab420623e1bad
---

# [Mesh](Mesh.md).GetNormals

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetNormals(List<Vector3> normals);
```

### Parameters

| Parameter | Description |
| --- | --- |
| normals | A list of vertex normals to populate. |

### Description

Gets the vertex normals of the Mesh.

The normal at each index corresponds to the vertex with the same index.  
  
Use this method instead of [normals](Mesh-normals.md) if you control the life cycle of the list passed in and you want to avoid allocating a new array with every access.  
  
Additional resources: [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) function.
