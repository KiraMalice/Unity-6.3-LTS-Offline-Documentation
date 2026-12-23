---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Animations.AnimationStreamSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Animations.AnimationStreamSource.html"
source_sha256: 2829a2f67cb4c7e5f256d6bf2499cc5cf1cd3a4466a3bd9292265452396ead2e
---

# AnimationStreamSource

enumeration

## Declaration

```csharp

```

### Description

Describes how an [AnimationStream](Animations.AnimationStream.md) is initialized

On every frame, the values in the [AnimationStream](Animations.AnimationStream.md) must be reinitialized. [AnimationStreamSource](Experimental.Animations.AnimationStreamSource.md) describes which values should be used: the default values as stored in the [Animator](Animator.md), or the result of previous inputs.

### Properties

| Property | Description |
| --- | --- |
| [DefaultValues](Experimental.Animations.AnimationStreamSource.DefaultValues.md) | AnimationStream will be initialized with the default values from the Animator. |
| [PreviousInputs](Experimental.Animations.AnimationStreamSource.PreviousInputs.md) | AnimationStream will be initialized with the values from the previous AnimationPlayableOutput connected to the same Animator. |
