---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateTransition-hasFixedDuration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateTransition-hasFixedDuration.html"
source_sha256: f6867868dbecec4c0a0126ebb7c0cc07886d25cf509009622e4f1d30775b2647
---

# [AnimatorStateTransition](Animations.AnimatorStateTransition.md).hasFixedDuration

## Declaration

```csharp
public bool hasFixedDuration;
```

### Description

Determines whether the duration of the transition is reported in a fixed duration in seconds or as a normalized time.

If `hasFixedDuration` is true, the transition duration is in seconds.  
  
If `hasFixedDuration` is false, the transition duration is in normalized time.  
  
**Note:** In normalized time, a duration of 1 makes the transition the same length as the state that triggered it. A value of 2, for instance, would make the transition twice as long as the state that triggered it.
