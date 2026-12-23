---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WrapMode.ClampForever.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WrapMode.ClampForever.html"
source_sha256: f3f736c2408afd678d0465f1651d8722b3061473ed1a97dad7fc993152e88855
---

# [WrapMode](WrapMode.md).ClampForever

## Declaration

```csharp

```

### Description

Plays back the animation. When it reaches the end, it will keep playing the last frame and never stop playing.

When playing backwards it will reach the first frame and will keep playing that.
This is useful for additive animations, which should never be stopped when they reach the maximum.  
  
Additional resources: [AnimationState.wrapMode](AnimationState-wrapMode.md), [AnimationState.time](AnimationState-time.md), [AnimationState.speed](AnimationState-speed.md) properties.
