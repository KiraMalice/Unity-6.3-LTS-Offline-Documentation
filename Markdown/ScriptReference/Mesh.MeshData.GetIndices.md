---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetIndices.html"
source_sha256: 4667c1d5d398acacde632ceeb9d19a2bd2a53d5c96aebeea9d05e2dece018061
---

# [Mesh.MeshData](Mesh.MeshData.md).GetIndices

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetIndices(NativeArray<ushort> outIndices,
int submesh,
bool applyBaseVertex = true);
```

## Declaration

```csharp
public void GetIndices(NativeArray<int> outIndices,
int submesh,
bool applyBaseVertex = true);
```

## Declaration

```csharp
public void GetIndices(NativeArray<ushort> outIndices,
int submesh,
int meshlod,
bool applyBaseVertex = true);
```

## Declaration

```csharp
public void GetIndices(NativeArray<int> outIndices,
int submesh,
int meshlod,
bool applyBaseVertex = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outIndices | The destination indices array. |
| submesh | The index of the sub-mesh to get the indices for. See [subMeshCount](Mesh.MeshData-subMeshCount.md). |
| applyBaseVertex | If true, Unity will apply base vertex offset to the returned indices. The default value is true. |
| meshlod | The Mesh LOD index to get the indices for. Use -1 to get the entire submesh. See also: [lodCount](Mesh.MeshData-lodCount.md). |

### Description

Populates an array with the indices for a given sub-mesh from the `MeshData`.

The destination array must have enough elements to hold the index buffer of the given sub-mesh. See [GetSubMesh](Mesh.MeshData.GetSubMesh.md) and [SubMeshDescriptor.indexCount](Rendering.SubMeshDescriptor-indexCount.md).
Additional resources: [Mesh.GetIndices](Mesh.GetIndices.md), [subMeshCount](Mesh.MeshData-subMeshCount.md), [GetSubMesh](Mesh.MeshData.GetSubMesh.md).
