---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.ApplyAndDisposeWritableMeshData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.ApplyAndDisposeWritableMeshData.html"
source_sha256: e8ec19c35d745eadbe17231fe4ad0bbbf86bfa0c1755d40ca54529c1f6738624
---

# [Mesh](Mesh.md).ApplyAndDisposeWritableMeshData

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public static void ApplyAndDisposeWritableMeshData(Mesh.MeshDataArray data,
Mesh mesh,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public static void ApplyAndDisposeWritableMeshData(Mesh.MeshDataArray data,
Mesh[] meshes,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public static void ApplyAndDisposeWritableMeshData(Mesh.MeshDataArray data,
List<Mesh> meshes,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The mesh data array, see [MeshDataArray](Mesh.MeshDataArray.md). |
| mesh | The destination Mesh. Mesh data array must be of size 1. |
| meshes | The destination Meshes. Must match the size of mesh data array. |
| flags | The mesh data update flags, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Applies data defined in `MeshData` structs to Mesh objects.

`ApplyAndDisposeWritableMeshData` takes a [MeshDataArray](Mesh.MeshDataArray.md) containing writeable `MeshData` structs, and applies the vertex buffer, index buffer, and sub-mesh data to [Mesh](Mesh.md) objects. Use this to create new Meshes using the C# Job System and Burst.  
  
After `ApplyAndDisposeWritableMeshData` is called, the `MeshDataArray` struct is disposed and can no longer be used.  
  
 Using this method, Unity performs very little data validation, so you must ensure your data is valid. In particular, you must ensure that the sub-mesh index range and topology are set to correct values. Sub-mesh indices, both indexStart and indexCount from [SubMeshDescriptor](Rendering.SubMeshDescriptor.md), must not overlap with any other sub-mesh indices.  
  
 When using Mesh LODs, you must also ensure that the provided index range for each of the sub-meshes is large enough to contain all levels of detail used within that sub-mesh. You can disable validation by setting `flags` to [MeshUpdateFlags.DontValidateLodRanges](Rendering.MeshUpdateFlags.DontValidateLodRanges.md).  
  
 Additional resources: [AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md), [MeshDataArray](Mesh.MeshDataArray.md), [MeshData](Mesh.MeshData.md).
