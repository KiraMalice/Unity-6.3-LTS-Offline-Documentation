---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.ResetTrigger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.ResetTrigger.html"
source_sha256: 565d4daf047162e8ecad0ceb2668ff3b2e758a11214c6e2470524101833889ce
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).ResetTrigger

## Declaration

```csharp
public void ResetTrigger(string name);
```

## Declaration

```csharp
public void ResetTrigger(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The parameter name. |
| id | The parameter ID. |

### Description

Resets the value of the given trigger parameter.

Use this to reset a Trigger [parameter](../Manual/AnimationParameters.md) in an Animator Controller that could still be active. Make sure to create a parameter in the Animator Controller with the same name. See [Animator.SetTrigger](Animator.SetTrigger.md) for more information about how to set a Trigger.
