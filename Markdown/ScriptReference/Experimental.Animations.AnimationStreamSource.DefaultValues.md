---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Animations.AnimationStreamSource.DefaultValues.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Animations.AnimationStreamSource.DefaultValues.html"
source_sha256: 215403103e71b107cef57ed3c86a33bec9a6d9d834175d7c9c1b507f805e6493
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AnimationStreamSource](Experimental.Animations.AnimationStreamSource.md).DefaultValues

## Declaration

```csharp

```

### Description

[AnimationStream](Animations.AnimationStream.md) will be initialized with the default values from the [Animator](Animator.md).

Before it is modified during [IAnimationJob.ProcessAnimation](Animations.IAnimationJob.ProcessAnimation.md) or [IAnimationJob.ProcessRootMotion](Animations.IAnimationJob.ProcessRootMotion.md), the [AnimationStream](Animations.AnimationStream.md) contains the default values of the associated [Animator](Animator.md).  
  
This is the default behaviour for an [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md).  
  
Additional resources: [AnimationPlayableOutputExtensions.SetAnimationStreamSource](Experimental.Animations.AnimationPlayableOutputExtensions.SetAnimationStreamSource.md).
