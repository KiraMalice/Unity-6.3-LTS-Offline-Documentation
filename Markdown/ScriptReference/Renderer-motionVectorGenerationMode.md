---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-motionVectorGenerationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-motionVectorGenerationMode.html"
source_sha256: 792a0b4e5fbd4ac1578d10df98cdf33ea000f689cd7f2e71ebb791c0f264c90c
---

# [Renderer](Renderer.md).motionVectorGenerationMode

## Declaration

```csharp
public MotionVectorGenerationMode motionVectorGenerationMode;
```

### Description

Specifies the mode for motion vector rendering.

Motion vectors track the per-pixel object velocity from one frame to the next. Using this information you can apply specific Image Effects such as motion blur or temporal anti-aliasing.  
  
[MotionVectorGenerationMode.Camera](MotionVectorGenerationMode.Camera.md): Use only camera movement to track motion.
[MotionVectorGenerationMode.Object](MotionVectorGenerationMode.Object.md): This object will have a per-object motion vector pass rendered.
[MotionVectorGenerationMode.ForceNoMotion](MotionVectorGenerationMode.ForceNoMotion.md): This object will have zero motion rendered.  
  
Additional resources: [DepthTextureMode.MotionVectors](DepthTextureMode.MotionVectors.md), [SkinnedMeshRenderer.skinnedMotionVectors](SkinnedMeshRenderer-skinnedMotionVectors.md), [PassType.MotionVectors](Rendering.PassType.MotionVectors.md), [SystemInfo.supportsMotionVectors](SystemInfo-supportsMotionVectors.md).
