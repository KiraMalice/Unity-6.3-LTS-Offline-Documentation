---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetIndexBufferData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetIndexBufferData.html"
source_sha256: 3ea8375a6019f327d96d176514904fbf531650c376d97f487ffbfcf823c1f53c
---

# [Mesh](Mesh.md).SetIndexBufferData

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetIndexBufferData(NativeArray<T> data,
int dataStart,
int meshBufferStart,
int count,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetIndexBufferData(T[] data,
int dataStart,
int meshBufferStart,
int count,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetIndexBufferData(List<T> data,
int dataStart,
int meshBufferStart,
int count,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Index buffer data array. |
| dataStart | The first element in the data to copy from. |
| meshBufferStart | The first element in the mesh index buffer to receive the data. |
| count | Count of indices to copy. |
| flags | Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Sets the data of the index buffer of the Mesh.

Note: This method is designed for advanced users aiming for maximum performance because it operates on the underlying mesh data structures that primarily work on raw index buffers, vertex buffers and mesh subset data. Using this method, Unity performs very little data validation, so you must ensure your data is valid.  
  
 In particular, you must ensure that the sub-mesh index range and topology are updated via [SetSubMesh](Mesh.SetSubMesh.md).  
  
By default, the index buffer `data` array is checked for out-of-bounds indices. `flags` parameter can be set to [MeshUpdateFlags.DontValidateIndices](Rendering.MeshUpdateFlags.DontValidateIndices.md)
to turn the validation off for performance reasons.  
  
For information about the difference between the simpler and more advanced methods of assigning data to a Mesh from script, see the notes on the [Mesh](Mesh.md) page.  
  
General usage pattern is:

```csharp
var mesh = new Mesh();

// setup vertex buffer data
mesh.vertices = ...;

// set index buffer
mesh.SetIndexBufferParams(...);
mesh.SetIndexBufferData(...);

// setup information about mesh subsets
mesh.subMeshCount = ...;
mesh.SetSubMesh(index, ...);
```

Additional resources: [SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [subMeshCount](Mesh-subMeshCount.md), [SetSubMesh](Mesh.SetSubMesh.md), [SetVertexBufferData](Mesh.SetVertexBufferData.md), [MeshUpdateFlags](Rendering.MeshUpdateFlags.md), [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
