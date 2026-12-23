---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.CrossFadeInFixedTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.CrossFadeInFixedTime.html"
source_sha256: efb3c29bed2954f634959a46ade5dfc96eb78df34a7210fb44353cbd53cabf9d
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).CrossFadeInFixedTime(int,float,int,float,float)

## Declaration

```csharp

```

## Declaration

```csharp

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
  
Additional resources: [AnimatorControllerPlayable.CrossFade](Animations.AnimatorControllerPlayable.CrossFade.md) for normalized times.
