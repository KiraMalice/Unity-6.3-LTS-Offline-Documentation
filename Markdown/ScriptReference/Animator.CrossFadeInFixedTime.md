---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.CrossFadeInFixedTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.CrossFadeInFixedTime.html"
source_sha256: 61369dcf58555edcbd915bb12b8454b0bce767b9e73c78ce9d04670f08f0b0a2
---

# [Animator](Animator.md).CrossFadeInFixedTime

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void CrossFadeInFixedTime(int stateHashName,
float fixedTransitionDuration,
int layer = -1,
float fixedTimeOffset = 0.0f,
float normalizedTransitionTime = 0.0f);
```

## Declaration

```csharp
public void CrossFadeInFixedTime(string stateName,
float fixedTransitionDuration,
int layer = -1,
float fixedTimeOffset = 0.0f,
float normalizedTransitionTime = 0.0f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stateName | The name of the state. |
| stateHashName | The hash name of the state. |
| fixedTransitionDuration | The duration of the transition (in seconds). |
| layer | The layer where the crossfade occurs. |
| fixedTimeOffset | The time of the state (in seconds). |
| normalizedTransitionTime | The time of the transition (normalized). |

### Description

Creates a crossfade from the current state to any other state using times in seconds.

When you specify a state name, or the string used to generate a hash, it should include the name of the parent layer. For example, if you have a `Run` state in the `Base Layer`, the name is `Base Layer.Run`.
When you use the `stateName` parameter, this method calls [Animator.StringToHash](Animator.StringToHash.md) internally. If you use this method with the same `stateName` often, precompute the hash and use the `stateHashName` parameter to improve performance.  
  
Additional resources: [Animator.CrossFade](Animator.CrossFade.md) for normalized times. [Animator.StringToHash](Animator.StringToHash.md) for how to get the hash from the name.
