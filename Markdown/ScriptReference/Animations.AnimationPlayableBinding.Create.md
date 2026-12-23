---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationPlayableBinding.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationPlayableBinding.Create.html"
source_sha256: 129478b98b26a7ecce93e961ee5850cdbc284b8c8db20ca6d117de4fbf51838d
---

# [AnimationPlayableBinding](Animations.AnimationPlayableBinding.md).Create

## Declaration

```csharp
public static Playables.PlayableBinding Create(string name,
Object key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the AnimationPlayableOutput. |
| key | A reference to a UnityEngine.Object that acts as a key for this binding. |

### Returns

**PlayableBinding**
Returns a [PlayableBinding](Playables.PlayableBinding.md) that contains information that is used to create an [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md).

### Description

Creates a [PlayableBinding](Playables.PlayableBinding.md) that contains information representing an [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md).
