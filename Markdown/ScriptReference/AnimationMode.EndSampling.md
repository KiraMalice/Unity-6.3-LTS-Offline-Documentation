---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationMode.EndSampling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationMode.EndSampling.html"
source_sha256: 9986d8def49a5447f473b605a8daa744f88180e79babbe8649e73529d6cc06e2
---

# [AnimationMode](AnimationMode.md).EndSampling

## Declaration

```csharp
public static void EndSampling();
```

### Description

Finish the sampling of the animation clip.

[EndSampling](AnimationMode.EndSampling.md) is called after [SampleAnimationClip](AnimationMode.SampleAnimationClip.md) returns.
This function must be called immediately following [SampleAnimationClip](AnimationMode.SampleAnimationClip.md).
See the script example on the [AnimationMode](AnimationMode.md)
page to see this behaviour.
