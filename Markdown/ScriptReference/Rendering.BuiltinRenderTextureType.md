---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinRenderTextureType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinRenderTextureType.html"
source_sha256: 2732d890ea4050079be475095e16c0bf974ee5a33ffbcaa77a430f17ad87afbb
---

# BuiltinRenderTextureType

enumeration

## Declaration

```csharp

```

### Description

Built-in temporary render textures produced during camera's rendering.

When camera is rendering the Scene, in some cases it can produce temporary render textures in the process (e.g. depth textures, deferred G-buffer etc.). This enum indicates these temporary render textures.  
  
BuiltinRenderTextureType can be used as a [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md) in some functions of [CommandBuffer](Rendering.CommandBuffer.md).  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md).

### Properties

| Property | Description |
| --- | --- |
| [PropertyName](Rendering.BuiltinRenderTextureType.PropertyName.md) | A globally set property name. |
| [BufferPtr](Rendering.BuiltinRenderTextureType.BufferPtr.md) | The raw RenderBuffer pointer to be used. |
| [RenderTexture](Rendering.BuiltinRenderTextureType.RenderTexture.md) | The given RenderTexture. |
| [CurrentActive](Rendering.BuiltinRenderTextureType.CurrentActive.md) | Currently active render target. |
| [CameraTarget](Rendering.BuiltinRenderTextureType.CameraTarget.md) | Target texture of currently rendering camera. |
| [Depth](Rendering.BuiltinRenderTextureType.Depth.md) | Camera's depth texture. |
| [DepthNormals](Rendering.BuiltinRenderTextureType.DepthNormals.md) | Camera's depth+normals texture. |
| [ResolvedDepth](Rendering.BuiltinRenderTextureType.ResolvedDepth.md) | Resolved depth buffer from deferred. |
| [GBuffer0](Rendering.BuiltinRenderTextureType.GBuffer0.md) | Deferred shading G-buffer #0 (typically diffuse color). |
| [GBuffer1](Rendering.BuiltinRenderTextureType.GBuffer1.md) | Deferred shading G-buffer #1 (typically specular + roughness). |
| [GBuffer2](Rendering.BuiltinRenderTextureType.GBuffer2.md) | Deferred shading G-buffer #2 (typically normals). |
| [GBuffer3](Rendering.BuiltinRenderTextureType.GBuffer3.md) | Deferred shading G-buffer #3 (typically emission/lighting). |
| [Reflections](Rendering.BuiltinRenderTextureType.Reflections.md) | Reflections gathered from default reflection and reflections probes. |
| [MotionVectors](Rendering.BuiltinRenderTextureType.MotionVectors.md) | Motion Vectors generated when the camera has motion vectors enabled. |
| [GBuffer4](Rendering.BuiltinRenderTextureType.GBuffer4.md) | Deferred shading G-buffer #4 (typically occlusion mask for static lights if any). |
| [GBuffer5](Rendering.BuiltinRenderTextureType.GBuffer5.md) | G-buffer #5 Available. |
| [GBuffer6](Rendering.BuiltinRenderTextureType.GBuffer6.md) | G-buffer #6 Available. |
| [GBuffer7](Rendering.BuiltinRenderTextureType.GBuffer7.md) | G-buffer #7 Available. |
