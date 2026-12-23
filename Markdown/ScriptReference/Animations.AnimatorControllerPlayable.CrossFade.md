---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.CrossFade.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.CrossFade.html"
source_sha256: e7e22e3ce10ecd28908638842e811c81d0f97d7da411ee6df2f7cf2bff14d087
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).CrossFade(string,float,int,float,float)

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
| normalizedTransitionDuration | The duration of the transition (normalized). |
| layer | The layer where the crossfade occurs. |
| normalizedTimeOffset | The time of the state (normalized). |
| normalizedTransitionTime | The time of the transition (normalized). |

### Description

Creates a crossfade from the current state to any other state using normalized times.

When you specify a state name, or the string used to generate a hash, it should include the name of the parent layer. For example, if you have a `Run` state in the `Base Layer`, the name is `Base Layer.Run`.  
  
Additional resources: [AnimatorControllerPlayable.CrossFadeInFixedTime](Animations.AnimatorControllerPlayable.CrossFadeInFixedTime.md) for times in seconds.
