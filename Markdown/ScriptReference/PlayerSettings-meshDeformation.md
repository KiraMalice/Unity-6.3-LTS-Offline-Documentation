---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-meshDeformation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-meshDeformation.html"
source_sha256: d073180488cba1522f88f9dbf13948897560d081ec24d9e06c70bc968f957909
---

# [PlayerSettings](PlayerSettings.md).meshDeformation

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static MeshDeformation meshDeformation;
```

### Description

Specifies which method Unity uses to process mesh deformations for skinning.

If set to [MeshDeformation.CPU](MeshDeformation.CPU.md), Unity uses the CPU to process mesh deformations.  
  
 If set to [MeshDeformation.GPU](MeshDeformation.GPU.md), Unity uses compute shaders to process mesh deformations on the GPU, and creates one dispatch call for each mesh and active blendshape. If you build for a graphics API that supports compute shaders and you render many skinned meshes, use [MeshDeformation.GPUBatched](MeshDeformation.GPUBatched.md) for better performance.  
  
 If set to [MeshDeformation.GPUBatched](MeshDeformation.GPUBatched.md), Unity uses compute shaders to process mesh deformations on the GPU, and combines multiple meshes and blendshapes into batches. See [MeshDeformation.GPUBatched](MeshDeformation.GPUBatched.md) for more information.  
  
 The default value is [MeshDeformation.GPUBatched](MeshDeformation.GPUBatched.md).
