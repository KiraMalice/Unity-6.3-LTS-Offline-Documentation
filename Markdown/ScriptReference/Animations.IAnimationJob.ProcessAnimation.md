---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IAnimationJob.ProcessAnimation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IAnimationJob.ProcessAnimation.html"
source_sha256: 75e6f8b4c9b72382ce3bd0cc0aa2385e7e461af160d6b6fc00b06c9ab3cb03af
---

# [IAnimationJob](Animations.IAnimationJob.md).ProcessAnimation

## Declaration

```csharp
public void ProcessAnimation(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream to work on. |

### Description

Defines what to do when processing the animation.

This method is called after [IAnimationJob.ProcessRootMotion](Animations.IAnimationJob.ProcessRootMotion.md). Depending on [Animator.cullingMode](Animator-cullingMode.md), it is possible this method won't be called.
