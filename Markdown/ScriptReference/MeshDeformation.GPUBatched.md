---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshDeformation.GPUBatched.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshDeformation.GPUBatched.html"
source_sha256: 121c143f49de74cec18d0fc083869767d6196f057d153a15367eae1fdc8cccd0
---

# [MeshDeformation](MeshDeformation.md).GPUBatched

## Declaration

```csharp

```

### Description

Enables Unity using compute shaders to process mesh deformations on the GPU, and combining multiple meshes and blendshapes into batches.

If you enable this property, Unity uses batching and reordering to combine meshes and blendshapes into fewer dispatch calls to the GPU.   
  
 Batching provides better performance on high-end platforms. Unity can process multiple meshes more quickly and reduce synchronisation issues. On other platforms, you might need to use [MeshDeformation.GPU](MeshDeformation.GPU.md) instead, because batching uses dynamic branching which has a high resource intensity.  
  
 Unity uses batching if the following applies:

- The Graphics API supports batching.
- You process 3 or more batchable meshes in one frame - this is the number of meshes where batching usually becomes faster than [non-batched GPU skinning](MeshDeformation.GPU.md).

To make sure a mesh is batchable, check the mesh is compatible with standard non-batched GPU skinning, and that its vertex data layout exactly matches one of the following:

- position
- position, normal
- position, normal, tangent

If Unity can't use batching, it reverts to non-batched GPU skinning.
