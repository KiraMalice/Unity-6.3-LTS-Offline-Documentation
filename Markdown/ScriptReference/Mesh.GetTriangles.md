---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetTriangles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetTriangles.html"
source_sha256: 3ab620147071638839e8f0dc0e998e796b284ceb7c9437d8e97c0b637ce89f9c
---

# [Mesh](Mesh.md).GetTriangles

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int[] GetTriangles(int submesh);
```

## Declaration

```csharp
public int[] GetTriangles(int submesh,
bool applyBaseVertex = true);
```

## Declaration

```csharp
public int[] GetTriangles(int submesh,
int meshLod,
bool applyBaseVertex);
```

## Declaration

```csharp
public void GetTriangles(List<int> triangles,
int submesh,
bool applyBaseVertex = true);
```

## Declaration

```csharp
public void GetTriangles(List<int> triangles,
int submesh,
int meshLod,
bool applyBaseVertex);
```

## Declaration

```csharp
public void GetTriangles(List<int> triangles,
int submesh);
```

## Declaration

```csharp
public void GetTriangles(List<ushort> triangles,
int submesh,
bool applyBaseVertex);
```

## Declaration

```csharp
public void GetTriangles(List<ushort> triangles,
int submesh,
int meshLod,
bool applyBaseVertex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| triangles | A list of vertex indices to populate. Any existing items in the list are replaced. |
| submesh | The sub-mesh index. See [subMeshCount](Mesh-subMeshCount.md). |
| applyBaseVertex | True (default value) will apply base vertex offset to returned indices. |
| meshLod | The Mesh LOD index. Use -1 to get triangles for the entire sub-mesh including all levels of detail. |

### Description

Fetches the triangle list for the specified sub-mesh on this object.

Each integer in the returned triangle list is a vertex index, which is used as an offset into the Mesh's vertex arrays. See [vertices](Mesh-vertices.md) and [GetVertices](Mesh.GetVertices.md). The triangle list contains a multiple of three indices, one for each corner in each triangle.  
  
A sub-mesh represents a list of triangles that are rendered using a single [Material](Material.md). When the Mesh is used with a [Renderer](Renderer.md) that has multiple materials, you should ensure that there is one sub-mesh per Material.  
  
Call the method overload with a `List<int>` parameter if you control the life cycle of the index buffer and wish to avoid allocation of a new array with every access.  
  
Additional resources: [subMeshCount](Mesh-subMeshCount.md).
