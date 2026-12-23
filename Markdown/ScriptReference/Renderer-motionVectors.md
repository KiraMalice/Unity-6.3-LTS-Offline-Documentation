---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-motionVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-motionVectors.html"
source_sha256: 8ddb23f3011217a1fcc6eb4754d87dd8aa56b99cab174d59e8cf2a3308f76b51
---

**Method group is Obsolete**

# [Renderer](Renderer.md).motionVectors

## Declaration

```csharp
Obsolete 

public bool motionVectors;
```

### Description

Specifies whether this renderer has a per-object motion vector pass.

If set to true, this object will have a per-object motion vector pass rendererd (in addition to the default camera reconstruction motion vectors). Motion vectors track the per-pixel object velocity from one frame to the next. Using this information you can apply specific Image Effects such as motion blur or temporal anti-aliasing.  
  
Additional resources: [DepthTextureMode.MotionVectors](DepthTextureMode.MotionVectors.md), [SkinnedMeshRenderer.skinnedMotionVectors](SkinnedMeshRenderer-skinnedMotionVectors.md), [PassType.MotionVectors](Rendering.PassType.MotionVectors.md), [SystemInfo.supportsMotionVectors](SystemInfo-supportsMotionVectors.md).
