---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.PlayInFixedTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.PlayInFixedTime.html"
source_sha256: a4a231db236135f73c8141fd87680458c3381e4da179d4ea07bd431da9e81103
---

# [Animator](Animator.md).PlayInFixedTime

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void PlayInFixedTime(string stateName,
int layer = -1,
float fixedTime = float.NegativeInfinity);
```

## Declaration

```csharp
public void PlayInFixedTime(int stateNameHash,
int layer = -1,
float fixedTime = float.NegativeInfinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stateName | The state name. |
| stateNameHash | The state hash name. If stateNameHash is 0, it changes the current state time. |
| layer | The layer index. If layer is -1, it plays the first state with the given state name or hash. |
| fixedTime | The time offset (in seconds). |

### Description

Plays a state.

When you specify a state name, or the string used to generate a hash, it should include the name of the parent layer. For example, if you have a `Run` state in the `Base Layer`, the name is `Base Layer.Run`.
When you use the `stateName` parameter, this method calls [Animator.StringToHash](Animator.StringToHash.md) internally. If you use this method with the same `stateName` often, precompute the hash and use the `stateHashName` parameter to improve performance.  
  
Additional resources: [Animator.StringToHash](Animator.StringToHash.md) for how to get a hash from the name.
