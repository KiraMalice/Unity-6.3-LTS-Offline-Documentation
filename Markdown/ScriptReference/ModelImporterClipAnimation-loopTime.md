---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterClipAnimation-loopTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterClipAnimation-loopTime.html"
source_sha256: df22f4aa847d60a1a052c3fbae742a7e1a5ecc531a0df6afb87f9cfae27011a6
---

# [ModelImporterClipAnimation](ModelImporterClipAnimation.md).loopTime

## Declaration

```csharp
public bool loopTime;
```

### Description

Controls whether Unity blends the first and last frames to create smooth time-based looping.

This property specifically handles the temporal aspect of looping by ensuring smooth transitions between the end and beginning of the animation clip.  
  
When enabled, Unity analyzes the first and last frames of the animation and applies blending to eliminate discontinuities in the animation curves over time. This prevents jarring jumps when the animation loops.  
  
This differs from [ModelImporterClipAnimation.loop](ModelImporterClipAnimation-loop.md) which simply determines whether the clip repeats, and [ModelImporterClipAnimation.loopPose](ModelImporterClipAnimation-loopPose.md) which handles pose blending for spatial continuity.  
  
Typically used in combination with `loop = true` for cyclical animations where temporal smoothness is important, such as walk cycles or ambient animations.
