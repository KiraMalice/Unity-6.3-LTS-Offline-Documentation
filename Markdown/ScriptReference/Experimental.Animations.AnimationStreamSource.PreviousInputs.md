---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Animations.AnimationStreamSource.PreviousInputs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Animations.AnimationStreamSource.PreviousInputs.html"
source_sha256: 4612da74f630fb9adb6b31b7523d25fb9873555b7c2d64c3a5b84d40023f870d
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AnimationStreamSource](Experimental.Animations.AnimationStreamSource.md).PreviousInputs

## Declaration

```csharp

```

### Description

[AnimationStream](Animations.AnimationStream.md) will be initialized with the values from the previous [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) connected to the same [Animator](Animator.md).

Before it is modified during [IAnimationJob.ProcessAnimation](Animations.IAnimationJob.ProcessAnimation.md) or [IAnimationJob.ProcessRootMotion](Animations.IAnimationJob.ProcessRootMotion.md), the [AnimationStream](Animations.AnimationStream.md) contains the values written by any previous inputs.  
  
Additional resources: [AnimationPlayableOutputExtensions.SetAnimationStreamSource](Experimental.Animations.AnimationPlayableOutputExtensions.SetAnimationStreamSource.md).
