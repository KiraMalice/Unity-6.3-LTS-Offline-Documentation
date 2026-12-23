---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterClipAnimation-loop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterClipAnimation-loop.html"
source_sha256: 9b31b3dc735af75a6aa04df3f2aea72bf973d51cbece59111e2c7476344fdaa8
---

# [ModelImporterClipAnimation](ModelImporterClipAnimation.md).loop

## Declaration

```csharp
public bool loop;
```

### Description

Determines whether the animation clip should loop continuously.

When set to true, the animation clip seamlessly repeats from the beginning when it reaches the end. This is useful for cyclical animations like walking, running, or idle animations.  
  
When false, the animation plays once and stops at the last frame. This is typically used for one-time actions like attacks, jumps, or cutscene animations.  
  
**Note**: This property works in conjunction with [ModelImporterClipAnimation.loopTime](ModelImporterClipAnimation-loopTime.md) and [ModelImporterClipAnimation.loopPose](ModelImporterClipAnimation-loopPose.md) to control different aspects of looping behavior.
