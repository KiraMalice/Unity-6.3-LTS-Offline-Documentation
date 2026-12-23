---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorTransitionBase.AddCondition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorTransitionBase.AddCondition.html"
source_sha256: 68ad1181238ec1ca34c4185a3958a66f4b82719191c3c4ec8a6902614107ef83
---

# [AnimatorTransitionBase](Animations.AnimatorTransitionBase.md).AddCondition

## Declaration

```csharp
public void AddCondition(Animations.AnimatorConditionMode mode,
float threshold,
string parameter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mode | The [AnimatorCondition](Animations.AnimatorCondition.md) mode of the condition. |
| threshold | The threshold value of the condition. |
| parameter | The name of the parameter. |

### Description

Utility function to add a condition to a transition.

An example showing usage of this API can be found at the [AnimatorController](Animations.AnimatorController.md) page.
