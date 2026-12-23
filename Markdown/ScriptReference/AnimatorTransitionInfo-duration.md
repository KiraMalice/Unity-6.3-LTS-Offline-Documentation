---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorTransitionInfo-duration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorTransitionInfo-duration.html"
source_sha256: 7df623aada562377bdd28a2dde36b97418c89042e1a6013c7e4c3ccaaea2650b
---

# [AnimatorTransitionInfo](AnimatorTransitionInfo.md).duration

## Declaration

```csharp
public float duration;
```

### Description

Duration of the transition.

Depending on [AnimatorTransitionInfo.durationUnit](AnimatorTransitionInfo-durationUnit.md) the duration can either be expressed in seconds (i.e. [DurationUnit.Fixed](DurationUnit.Fixed.md)) or in percentage (i.e. [DurationUnit.Normalized](DurationUnit.Normalized.md)). A normalized duration is based on the source state duration.  
  
Note: a normalized duration converted in seconds can change from frame to frame, since the source state duration can change depending on varying factors, like the weights in a blendtree.
