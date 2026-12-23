---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsMotionVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsMotionVectors.html"
source_sha256: 174ce73ea6be19ae5143bd9fafc4c117eddce73ab5187507b154c00d16bf0fc8
---

# [SystemInfo](SystemInfo.md).supportsMotionVectors

## Declaration

```csharp
public static bool supportsMotionVectors;
```

### Description

Whether motion vectors are supported on this platform.

Will return true on platforms where motion vectors are supported. This means that the target supports [RenderTextureFormat.RGHalf](RenderTextureFormat.RGHalf.md) and the configured motion vector shader is supported.  
  
Additional resources: [Renderer.motionVectorGenerationMode](Renderer-motionVectorGenerationMode.md), [Camera.depthTextureMode](Camera-depthTextureMode.md), [SkinnedMeshRenderer.skinnedMotionVectors](SkinnedMeshRenderer-skinnedMotionVectors.md), [PassType.MotionVectors](Rendering.PassType.MotionVectors.md), [DepthTextureMode.MotionVectors](DepthTextureMode.MotionVectors.md), [BuiltinShaderType.MotionVectors](Rendering.BuiltinShaderType.MotionVectors.md).
