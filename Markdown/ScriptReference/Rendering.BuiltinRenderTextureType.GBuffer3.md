---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinRenderTextureType.GBuffer3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinRenderTextureType.GBuffer3.html"
source_sha256: 5af3819a6050290dc58b712e7c43ccebecb06e94a117c5dccb0aa23c74bef3e4
---

# [BuiltinRenderTextureType](Rendering.BuiltinRenderTextureType.md).GBuffer3

## Declaration

```csharp

```

### Description

Deferred shading G-buffer #3 (typically emission/lighting).

Built-in deferred shaders put ambient & emission into RGB channels of this texture. And then the lights are also added there during lighting pass. But your own custom shaders could be outputting anything there of course.  
  
Note that GBuffer3 render texture is not created when the current camera is using HDR; instead emission/lighting is rendered directly into
a camera's target texture. You'll need to use [CameraTarget](Rendering.BuiltinRenderTextureType.CameraTarget.md) render texture type to handle the HDR camera case.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md).
