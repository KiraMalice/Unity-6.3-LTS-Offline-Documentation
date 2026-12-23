---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetUVs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetUVs.html"
source_sha256: ba7aab5813b634683f8bc8a6667b23f50eac8fb8af9a9e0ab7afbb84aa43dbd7
---

# [Mesh.MeshData](Mesh.MeshData.md).GetUVs

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetUVs(int channel,
NativeArray<Vector2> outUVs);
```

## Declaration

```csharp
public void GetUVs(int channel,
NativeArray<Vector3> outUVs);
```

## Declaration

```csharp
public void GetUVs(int channel,
NativeArray<Vector4> outUVs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channel | The UV channel, in [0..7] range. |
| outUVs | The destination texture coordinates array. |

### Description

Populates an array with the UVs from the `MeshData`.

The destination array must have at least [vertexCount](Mesh.MeshData-vertexCount.md) elements. The UV at each index corresponds to the vertex with the same index.
Texture coordinate data will be converted into [Vector2](Vector2.md), [Vector3](Vector3.md) or [Vector4](Vector4.md) format as needed.
Additional resources: [Mesh.GetUVs](Mesh.GetUVs.md), [HasVertexAttribute](Mesh.MeshData.HasVertexAttribute.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
