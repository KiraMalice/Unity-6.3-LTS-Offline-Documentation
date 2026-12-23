---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Animations.AnimationPlayableOutputExtensions.SetAnimationStreamSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Animations.AnimationPlayableOutputExtensions.SetAnimationStreamSource.html"
source_sha256: 90ce6c105381c7a84c730005cf2a12f364f197ef08cc81697fa917e5db89ad95
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AnimationPlayableOutputExtensions](Experimental.Animations.AnimationPlayableOutputExtensions.md).SetAnimationStreamSource

## Declaration

```csharp
public static void SetAnimationStreamSource(Animations.AnimationPlayableOutput output,
Experimental.Animations.AnimationStreamSource streamSource);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) instance that calls this method. |
| streamSource | The [AnimationStreamSource](Experimental.Animations.AnimationStreamSource.md) to apply on this output. |

### Description

Sets the stream source for the specified [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md).

When setting the [AnimationStreamSource](Experimental.Animations.AnimationStreamSource.md) of the output to [AnimationStreamSource.DefaultValues](Experimental.Animations.AnimationStreamSource.DefaultValues.md), the [AnimationStream](Animations.AnimationStream.md) of this output initalizes every frame with the default values of the [Animator](Animator.md).  
  
When setting the [AnimationStreamSource](Experimental.Animations.AnimationStreamSource.md) of the output to [AnimationStreamSource.PreviousInputs](Experimental.Animations.AnimationStreamSource.PreviousInputs.md), the [AnimationStream](Animations.AnimationStream.md) of this output initalizes every frame with the result of any previously evaluated outputs on the same [Animator](Animator.md).  
  
If you use the graph connected to an [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) to post-process the result of other Animation graphs connected to the same [Animator](Animator.md), you should use [AnimationStreamSource.PreviousInputs](Experimental.Animations.AnimationStreamSource.PreviousInputs.md). For example, if you use the [AnimationStream](Animations.AnimationStream.md) to build an Inverse Kinematics constraint to post-process the built-in [AnimatorController](Animations.AnimatorController.md), your [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) should be set to [AnimationStreamSource.PreviousInputs](Experimental.Animations.AnimationStreamSource.PreviousInputs.md).  
  
In order to start the [AnimationStream](Animations.AnimationStream.md) from a blank slate, you should use [AnimationStreamSource.DefaultValues](Experimental.Animations.AnimationStreamSource.DefaultValues.md).
For example, to build a custom animation source starting from the default pose, the [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) should be set to [AnimationStreamSource.DefaultValues](Experimental.Animations.AnimationStreamSource.DefaultValues.md).  
  
Additional resources: [AnimationStreamSource](Experimental.Animations.AnimationStreamSource.md).
