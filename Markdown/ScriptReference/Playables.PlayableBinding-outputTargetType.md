---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBinding-outputTargetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBinding-outputTargetType.html"
source_sha256: bee5013db085cf024a119621e9b95ddaa3df12d2c3092646680f496d7a752e55
---

# [PlayableBinding](Playables.PlayableBinding.md).outputTargetType

## Declaration

```csharp
public Type outputTargetType;
```

### Description

The type of target required by the [PlayableOutput](Playables.PlayableOutput.md) for this PlayableBinding.

For example, the [AnimationPlayableBinding.Create](Animations.AnimationPlayableBinding.Create.md) method returns a PlayableBinding where the outputTargetType is typeof(Animator). If the binding represents a [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md), the outputTargetType corresponds with the type parameter passed in [ScriptPlayableOutput.Create](Playables.ScriptPlayableOutput.Create.md).
