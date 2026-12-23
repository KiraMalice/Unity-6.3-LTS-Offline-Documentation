---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DepthTextureMode.MotionVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DepthTextureMode.MotionVectors.html"
source_sha256: 851b8d367e842796bdc46165c503af0a6e02cd487c60948d90f05eb60d3601ef
---

# [DepthTextureMode](DepthTextureMode.md).MotionVectors

## Declaration

```csharp

```

### Description

Specifies whether motion vectors should be rendered (if possible).

When set, the camera renders another pass (after opaque but before Image Effects): First, a full screen pass is rendered to reconstruct screen-space motion from the camera movement, then, any moving objects have a custom pass to render their object-specific motion. The buffer uses the [RenderTextureFormat.RGHalf](RenderTextureFormat.RGHalf.md) format, so this feature only works on platforms where this format is supported.  
  
Motion vectors capture the per-pixel, screen-space motion of objects from one frame to the next. Use this velocity to reconstruct previous positions, calculate blur for motion blur, or implement temporal anti-aliasing.  
  
To access the generated motion vectors, you can simple read the texture sampler: sampler2D\_half \_CameraMotionVectorsTexture in any opaque Image Effect.  
  
Additional resources: [Renderer.motionVectorGenerationMode](Renderer-motionVectorGenerationMode.md), [Camera.depthTextureMode](Camera-depthTextureMode.md), [SkinnedMeshRenderer.skinnedMotionVectors](SkinnedMeshRenderer-skinnedMotionVectors.md), [PassType.MotionVectors](Rendering.PassType.MotionVectors.md), [SystemInfo.supportsMotionVectors](SystemInfo-supportsMotionVectors.md).
