---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationClip.AddEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip.AddEvent.html"
source_sha256: 6cab9ef15818135944f07975af75bfca471ad56f79f57ab95a94cd30848cc2c8
---

# [AnimationClip](AnimationClip.md).AddEvent

[Switch to Manual](../Manual/class-AnimationClip.md "Go to AnimationClip Component in the Manual")

## Declaration

```csharp
public void AddEvent(AnimationEvent evt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | AnimationEvent to add. |

### Description

Adds an animation event to the clip.

Note that events added with AddEvent persist until play mode
is exited or the is player quit. If you want to add an event to a clip persistently,
use [AnimationUtility.SetAnimationEvents](AnimationUtility.SetAnimationEvents.md) from the Unity editor.  
  
Additional resources: [AnimationEvent](AnimationEvent.md), [AnimationUtility](AnimationUtility.md) classes.
