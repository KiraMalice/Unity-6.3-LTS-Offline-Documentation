---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStream.CopyAnimationStreamMotion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStream.CopyAnimationStreamMotion.html"
source_sha256: 0d5d0d98e22ab9a2385e81b4768330d7f0fdf82534d500ccffb010ae34c0d8af
---

# [AnimationStream](Animations.AnimationStream.md).CopyAnimationStreamMotion

## Declaration

```csharp
public void CopyAnimationStreamMotion(Animations.AnimationStream animationStream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animationStream | The source animation stream with the motion to deep copy. |

### Description

Deep copies motion from a source animation stream to the current animation stream.

The copied motion includes velocity, angular velocity, and other hidden velocity properties such as avatar foot velocity.
