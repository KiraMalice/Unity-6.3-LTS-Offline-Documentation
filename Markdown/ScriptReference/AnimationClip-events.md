---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationClip-events.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip-events.html"
source_sha256: 43aecbdb40a71575fc853695c4f12e33e6ca1a7e2ecbc730d780a943aca150bf
---

# [AnimationClip](AnimationClip.md).events

[Switch to Manual](../Manual/class-AnimationClip.md "Go to AnimationClip Component in the Manual")

## Declaration

```csharp
public AnimationEvent[] events;
```

### Description

Animation Events for this animation clip.

Modified events will only persist until play mode
is exited or the player is quit. If you want to add an event to a clip persistently,
use [AnimationUtility.SetAnimationEvents](AnimationUtility.SetAnimationEvents.md) from the Unity editor.  
  
Additional resources: [AnimationUtility](AnimationUtility.md) classes.
