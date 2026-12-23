---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetSubMeshes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetSubMeshes.html"
source_sha256: a9f289be1e8bffcb0f22ce85d980ab7c8ea5db75e8300e9948223db357eb0840
---

# [Mesh](Mesh.md).SetSubMeshes

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetSubMeshes(SubMeshDescriptor[] desc,
int start,
int count,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetSubMeshes(SubMeshDescriptor[] desc,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetSubMeshes(List<SubMeshDescriptor> desc,
int start,
int count,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetSubMeshes(List<SubMeshDescriptor> desc,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetSubMeshes(NativeArray<T> desc,
int start,
int count,
Rendering.MeshUpdateFlags flags);
```

## Declaration

```csharp
public void SetSubMeshes(NativeArray<T> desc,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| desc | An array or list of sub-mesh data descriptors. |
| start | Index of the first element to take from the array or list in `desc`. |
| count | Number of elements to take from the array or list in `desc`. |
| flags | (Optional) Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Sets information defining all sub-meshes in this [Mesh](Mesh.md), replacing any existing sub-meshes.

Note that [SetSubMeshes](Mesh.SetSubMeshes.md), [SetSubMesh](Mesh.SetSubMesh.md), [SubMeshDescriptor](Rendering.SubMeshDescriptor.md), and [SetIndexBufferData](Mesh.SetIndexBufferData.md) are designed for maximum performance. These functions operate on the underlying mesh data structures involving raw index buffers, vertex buffers and mesh subset data. When you use these methods, Unity performs very little data validation, so you must ensure your data is valid.  
  
 In particular, you must ensure that the [SubMeshDescriptor](Rendering.SubMeshDescriptor.md) index ranges and [SubMeshDescriptor.topology](Rendering.SubMeshDescriptor-topology.md) values are set to correct values. SubMesh indices, both indexStart and indexCount, must not overlap with any other SubMesh indices.  
  
 You must also ensure that for each of the SubMesh's meshLod the lodrange is contained within the newly set index range. You may be required to invoke [Mesh.SetLods](Mesh.SetLods.md) prior to setting the SubMesh. You can disable validation by setting `flags` to [MeshUpdateFlags.DontValidateLodRanges](Rendering.MeshUpdateFlags.DontValidateLodRanges.md).
If using Mesh LODs, you must also ensure that the provided index range for each of the sub-meshes is large enough to contain all levels of detail used within that sub-mesh. You may be required to invoke [Mesh.SetLods](Mesh.SetLods.md) prior to setting the subMesh. You can disable validation by setting `flags` to [MeshUpdateFlags.DontValidateLodRanges](Rendering.MeshUpdateFlags.DontValidateLodRanges.md).  
  
 For information about the difference between the simpler and more advanced methods of assigning data to a Mesh from script, see [Mesh](Mesh.md).  
  
The [SubMeshDescriptor-bounds](Rendering.SubMeshDescriptor-bounds.md), [SubMeshDescriptor-firstVertex](Rendering.SubMeshDescriptor-firstVertex.md) and [SubMeshDescriptor-vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) values of [SubMeshDescriptor](Rendering.SubMeshDescriptor.md) are calculated automatically by `SetSubMeshes`, unless [MeshUpdateFlags.DontRecalculateBounds](Rendering.MeshUpdateFlags.DontRecalculateBounds.md) flag is passed. Note that this only applies to the bounds of the SubMesh. You must call [Mesh.RecalculateBounds](Mesh.RecalculateBounds.md) to recalculate the bounds of the Mesh itself.  
  
 General usage pattern is:

```csharp
var mesh = new Mesh();

// setup vertex buffer data
mesh.vertices = ...;

// set index buffer
mesh.SetIndexBufferParams(...);
mesh.SetIndexBufferData(...);

// setup information about mesh subsets
SubMeshDescriptor[] sm = new SubMeshDescriptor[] {...}
mesh.SetSubMeshes(sm);

// update bounds of the mesh
mesh.RecalculateBounds();
```

For details on what data to set up for each sub-mesh, see [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).  
  
Additional resources: [subMeshCount](Mesh-subMeshCount.md), [GetSubMesh](Mesh.GetSubMesh.md), [SetSubMesh](Mesh.SetSubMesh.md), [SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [SetIndexBufferData](Mesh.SetIndexBufferData.md), [MeshUpdateFlags](Rendering.MeshUpdateFlags.md).
