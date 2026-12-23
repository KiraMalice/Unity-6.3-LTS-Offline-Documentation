---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshDeformation.GPU.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshDeformation.GPU.html"
source_sha256: f687f4b2b0992a7c11dfd312cf8c4c6586d3469f1e72079bdf7df2358cb5bcef
---

# [MeshDeformation](MeshDeformation.md).GPU

## Declaration

```csharp

```

### Description

Enables Unity using compute shaders to process mesh deformations on the GPU.

Unity creates one dispatch call for each mesh and active blendshape. If you build for a graphics API that supports compute shaders and you render many skinned meshes, use [MeshDeformation.GPUBatched](MeshDeformation.GPUBatched.md) for better performance.  
  
 `MeshDeformation.GPU` works on all graphics APIs that support compute shaders, except OpenGL.
