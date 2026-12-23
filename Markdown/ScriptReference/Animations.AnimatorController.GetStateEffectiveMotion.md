---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.GetStateEffectiveMotion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.GetStateEffectiveMotion.html"
source_sha256: c1f6c4ba3d56ce74d26bc119df2f2dd7400ed6d26057407e8b3dea39352daea9
---

# [AnimatorController](Animations.AnimatorController.md).GetStateEffectiveMotion

## Declaration

```csharp
public Motion GetStateEffectiveMotion(Animations.AnimatorState state);
```

## Declaration

```csharp
public Motion GetStateEffectiveMotion(Animations.AnimatorState state,
int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The AnimatorState which we want the Motion. |
| layerIndex | The layer that is queried. |

### Description

Gets the effective Motion for the AnimatorState. The Motion is either stored in the AnimatorStateMachine or in the AnimatorLayer's ovverrides. Use this function to get the Motion that is effectively used.
