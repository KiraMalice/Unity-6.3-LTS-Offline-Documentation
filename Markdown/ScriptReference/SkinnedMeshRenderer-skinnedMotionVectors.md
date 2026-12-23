---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer-skinnedMotionVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer-skinnedMotionVectors.html"
source_sha256: 3d638d4bf75b7a248257b4a1c5770acc76d06149e31c4b68195b0954338fdee7
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).skinnedMotionVectors

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public bool skinnedMotionVectors;
```

### Description

Specifies whether skinned motion vectors should be used for this renderer.

If set to true, the SkinnedMeshRenderer generates vectors using skinning data from the current and last frame to calculate the per-pixel object movement. This means that the motion vector buffer captures small object movements. (For example; a character moving an arm.)  
  
Skinned motion vectors are important for characters with animation. There is a cost to skinned motion vectors, though; they require twice as much memory per skinned mesh because the graphics memory on the GPU becomes double buffered (one buffer for the current frame and one buffer for the previous frame). The buffers track motion between frames; the velocity is the current frame's position minus the last frame's position.  
  
Additional resources: [DepthTextureMode.MotionVectors](DepthTextureMode.MotionVectors.md), [Renderer.motionVectorGenerationMode](Renderer-motionVectorGenerationMode.md), [PassType.MotionVectors](Rendering.PassType.MotionVectors.md), [SystemInfo.supportsMotionVectors](SystemInfo-supportsMotionVectors.md).
