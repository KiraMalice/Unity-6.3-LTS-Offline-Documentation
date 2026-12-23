---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorState-cycleOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorState-cycleOffset.html"
source_sha256: 0c3721e45bca8bce4a83f1704f5d27c50b0609f374270b34f01fc26cd5126e13
---

# [AnimatorState](Animations.AnimatorState.md).cycleOffset

## Declaration

```csharp
public float cycleOffset;
```

### Description

Offset at which the animation loop starts. Useful for synchronizing looped animations.
Units is normalized time.

AnimationClip loop time needs to be checked to use cycle offset, otherwise cycle offset won't have any effect.
Valid range is 0 to 1.0.
