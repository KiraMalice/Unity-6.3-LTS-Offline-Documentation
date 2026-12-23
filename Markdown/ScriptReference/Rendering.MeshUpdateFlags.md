---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MeshUpdateFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MeshUpdateFlags.html"
source_sha256: f3f60673a6b0115c487b565747ec2cf350541e2f4bccf68e5ee26525b3937b73
---

# MeshUpdateFlags

enumeration

## Declaration

```csharp

```

### Description

Mesh data update flags.

Some advanced [Mesh](Mesh.md) functions like [Mesh.SetVertexBufferData](Mesh.SetVertexBufferData.md), [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md), [Mesh.SetSubMesh](Mesh.SetSubMesh.md) take
an optional `flags` parameter that controls behavior of these functions. In particular, these flags allow you to control what happens when a Mesh's data is updated.  
  
By default, Unity performs checks and validation on the data you supply when using these methods - for example, to check whether the indices array has any out-of-bounds values.  
  
These flags allow you to optionally omit some or all of these checks for the purpose of increasing performance. If you choose to omit these checks, you must ensure that the data you are supplying is valid.  
  
You can combine individual flags using the logical OR operator. For example: `MeshUpdateFlags.DontNotifyMeshUsers | MeshUpdateFlags.DontValidateIndices`.  
  
 For information about the difference between the simpler and more advanced methods of assigning data to a Mesh from script, see the notes on the [Mesh](Mesh.md) page.

### Properties

| Property | Description |
| --- | --- |
| [Default](Rendering.MeshUpdateFlags.Default.md) | Indicates that Unity should perform the default checks and validation when you update a Mesh's data. |
| [DontValidateIndices](Rendering.MeshUpdateFlags.DontValidateIndices.md) | Indicates that Unity should not check index values when you use Mesh.SetIndexBufferData to modify a Mesh's data. |
| [DontResetBoneBounds](Rendering.MeshUpdateFlags.DontResetBoneBounds.md) | Indicates that Unity should not reset skinned mesh bone bounds when you modify Mesh data using Mesh.SetVertexBufferData or Mesh.SetIndexBufferData. |
| [DontNotifyMeshUsers](Rendering.MeshUpdateFlags.DontNotifyMeshUsers.md) | Indicates that Unity should not notify Renderer components about a possible Mesh bounds change, when you modify Mesh data. |
| [DontRecalculateBounds](Rendering.MeshUpdateFlags.DontRecalculateBounds.md) | Indicates that Unity should not recalculate the bounds when you set Mesh data using Mesh.SetSubMesh. |
| [DontValidateLodRanges](Rendering.MeshUpdateFlags.DontValidateLodRanges.md) | Use this value to disable the validation of Mesh LOD ranges when modifying mesh data. |
