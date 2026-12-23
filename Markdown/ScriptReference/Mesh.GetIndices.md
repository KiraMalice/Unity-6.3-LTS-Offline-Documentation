---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetIndices.html"
source_sha256: bf253b6137c00bde4c8dac7843ab5613e54bcb3fb10941155cc940bf1ca967fc
---

# [Mesh](Mesh.md).GetIndices

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int[] GetIndices(int submesh,
bool applyBaseVertex = true);
```

## Declaration

```csharp
public int[] GetIndices(int submesh,
int meshLod,
bool applyBaseVertex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| submesh | The sub-mesh index. See [subMeshCount](Mesh-subMeshCount.md). |
| applyBaseVertex | True (default value) will apply base vertex offset to returned indices. |
| meshLod | The Mesh LOD index. Use -1 to get the entire sub-mesh. |

### Returns

**int[]**
Array with face indices.

### Description

Fetches the index list for the specified sub-mesh.

Each integer in the returned list is a vertex index, which is used as an offset into the Mesh's vertex arrays. See [vertices](Mesh-vertices.md) and [GetVertices](Mesh.GetVertices.md). The layout of the indices depends on the [MeshTopology](MeshTopology.md) of the sub-mesh. For example, a triangular mesh will return indices in multiples of three.  
  
A sub-mesh represents a list of triangles (or indices with a different [MeshTopology](MeshTopology.md)) that are rendered using a single [Material](Material.md). When the Mesh is used with a [Renderer](Renderer.md) that has multiple materials, you should ensure that there is one sub-mesh per Material.  
  
Call the method overload with a `List` parameter if you control the life cycle of the index buffer and wish to avoid allocation of a new array with every access.  
  
Additional resources: [subMeshCount](Mesh-subMeshCount.md), [GetTopology](Mesh.GetTopology.md), [MeshTopology](MeshTopology.md) enum, [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) function.

---

## Declaration

```csharp
public void GetIndices(List<int> indices,
int submesh,
bool applyBaseVertex = true);
```

## Declaration

```csharp
public void GetIndices(List<int> indices,
int submesh,
int meshLod,
bool applyBaseVertex);
```

## Declaration

```csharp
public void GetIndices(List<ushort> indices,
int submesh,
bool applyBaseVertex);
```

## Declaration

```csharp
public void GetIndices(List<ushort> indices,
int submesh,
int meshLod,
bool applyBaseVertex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | A list of indices to populate. |
| submesh | The sub-mesh index. See [subMeshCount](Mesh-subMeshCount.md). |
| applyBaseVertex | True (default value) will apply base vertex offset to returned indices. |
| meshLod | The Mesh LOD index. |

### Description

Use this method overload if you control the life cycle of the list passed in and you want to avoid allocating a new array with every access.
