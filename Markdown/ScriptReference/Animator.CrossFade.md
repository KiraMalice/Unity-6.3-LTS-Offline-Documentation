---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.CrossFade.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.CrossFade.html"
source_sha256: d781ce37342d67271d999befbdb91de502dcafe48e8a8168ffcc613a063e311f
---

# [Animator](Animator.md).CrossFade

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void CrossFade(string stateName,
float normalizedTransitionDuration,
int layer = -1,
float normalizedTimeOffset = float.NegativeInfinity,
float normalizedTransitionTime = 0.0f);
```

## Declaration

```csharp
public void CrossFade(int stateHashName,
float normalizedTransitionDuration,
int layer = -1,
float normalizedTimeOffset = 0.0f,
float normalizedTransitionTime = 0.0f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stateName | The name of the state. |
| stateHashName | The hash name of the state. |
| normalizedTransitionDuration | The duration of the transition (normalized). |
| layer | The layer where the crossfade occurs. |
| normalizedTimeOffset | The time of the state (normalized). |
| normalizedTransitionTime | The time of the transition (normalized). |

### Description

Creates a crossfade from the current state to any other state using normalized times.

When you specify a state name, or the string used to generate a hash, it should include the name of the parent layer. For example, if you have a `Run` state in the `Base Layer`, the name is `Base Layer.Run`.
When you use the `stateName` parameter, this method calls [Animator.StringToHash](Animator.StringToHash.md) internally. If you use this method with the same `stateName` often, precompute the hash and use the `stateHashName` parameter to improve performance.  
  
Additional resources: [Animator.CrossFadeInFixedTime](Animator.CrossFadeInFixedTime.md) for times in seconds. [Animator.StringToHash](Animator.StringToHash.md) for how to get a hash from the name.
