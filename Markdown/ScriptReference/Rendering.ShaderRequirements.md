---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderRequirements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderRequirements.html"
source_sha256: 201e5370d808a7935badbf16d42ca3a15bac56e87d1509c6d831747b02354eaa
---

# ShaderRequirements

enumeration

## Declaration

```csharp

```

### Description

Shader features required by a specific shader. Features are bit flags.

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.ShaderRequirements.None.md) | No shader requirements. |
| [BaseShaders](Rendering.ShaderRequirements.BaseShaders.md) | Indicates that basic shader capability i.e. Shader Model level 2.0 is required. |
| [Interpolators10](Rendering.ShaderRequirements.Interpolators10.md) | Indicates that support for at least 10 interpolators is required. |
| [Interpolators32](Rendering.ShaderRequirements.Interpolators32.md) | Indicates that support for at least 32 interpolators is required. |
| [MRT4](Rendering.ShaderRequirements.MRT4.md) | Indicates that support for multiple render targets (at least 4) is required i.e. support for fragment shaders that can output at least 4 values. |
| [MRT8](Rendering.ShaderRequirements.MRT8.md) | Indicates that support for multiple render targets (at least 8) is required i.e. support for fragment shaders that can output at least 8 values. |
| [Derivatives](Rendering.ShaderRequirements.Derivatives.md) | Indicates that support for derivative (ddx/ddy) instructions from the fragment shader stage is required. |
| [SampleLOD](Rendering.ShaderRequirements.SampleLOD.md) | Indicates that support for texture sampling from the fragment shader stage with an explicit mipmap level is required. |
| [FragCoord](Rendering.ShaderRequirements.FragCoord.md) | Indicates that support for pixel position (SV\_Position) input to the fragment shader stage is required. |
| [FragClipDepth](Rendering.ShaderRequirements.FragClipDepth.md) | Indicates that support for pixel depth (SV\_Position.zw) input to the fragment shader stage is required. |
| [Interpolators15Integers](Rendering.ShaderRequirements.Interpolators15Integers.md) | Indicates that support for at least 15 integers and interpolators in total are required. Unity bundles them together because it is extremely unlikely a GPU/API will ever exist that only has part of that. |
| [Texture2DArray](Rendering.ShaderRequirements.Texture2DArray.md) | Indicates that support for 2D array textures (Texture2DArray) is required. |
| [Instancing](Rendering.ShaderRequirements.Instancing.md) | Indicates that support for the SV\_InstanceID input semantic is required. |
| [Geometry](Rendering.ShaderRequirements.Geometry.md) | Indicates that geometry shader stage support is required. |
| [CubeArray](Rendering.ShaderRequirements.CubeArray.md) | Indicates that cubemap array (TextureCubeArray) support is required. |
| [Compute](Rendering.ShaderRequirements.Compute.md) | Indicates that compute shader support is required. |
| [RandomWrite](Rendering.ShaderRequirements.RandomWrite.md) | Indicates that support for random-write textures (UAVs) is required. |
| [TessellationCompute](Rendering.ShaderRequirements.TessellationCompute.md) | Indicates that support for tessellation using a compute shader for control point processing is required. The Metal graphics API requires this feature for tessellation. |
| [TessellationShaders](Rendering.ShaderRequirements.TessellationShaders.md) | Indicates that support for tessellation using hull and domain shader stages is required. |
| [SparseTexelResident](Rendering.ShaderRequirements.SparseTexelResident.md) | Indicates that support of sparse textures with sampling instructions that return residency information is requred. |
| [FramebufferFetch](Rendering.ShaderRequirements.FramebufferFetch.md) | Indicates that framebuffer fetch support is required. This is the ability to have fragment shader color arguments with in/out modifiers. |
| [MSAATextureSamples](Rendering.ShaderRequirements.MSAATextureSamples.md) | Indicates that support for MSAA textures (e.g. Texture2DMS) is required. |
| [SetRTArrayIndexFromAnyShader](Rendering.ShaderRequirements.SetRTArrayIndexFromAnyShader.md) | Indicates that support for setting the render target array index (SV\_RenderTargetArrayIndex) from all shader stages (not just from the geometry shader stage) is required. |
