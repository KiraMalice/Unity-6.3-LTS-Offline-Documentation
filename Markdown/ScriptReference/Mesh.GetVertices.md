---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetVertices.html"
source_sha256: 709d8cf550f8b9f3f6f1bc811a754de9e366c70cae690412b62f4796f505564d
---

# [Mesh](Mesh.md).GetVertices

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetVertices(List<Vector3> vertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | A list of vertex positions to populate. |

### Description

Gets the vertex positions of the Mesh.

Use this method instead of [vertices](Mesh-vertices.md) if you control the life cycle of the list passed in and you want to avoid allocating a new array with every access.  
  
Additional resources: [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) function.
