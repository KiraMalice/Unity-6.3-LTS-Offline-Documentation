---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.SetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.SetBool.html"
source_sha256: 4bc380c14f7512ebe73c11e282ab96f80b97e95b3363723c3c3e8c2a1fde2a31
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).SetBool

## Declaration

```csharp
public void SetBool(string name,
bool value);
```

## Declaration

```csharp
public void SetBool(int id,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The parameter name. |
| id | The parameter ID. |
| value | The new parameter value. |

### Description

Sets the value of the given boolean parameter.

Use AnimatorControllerPlayable.SetBool to pass Boolean values to an [Animator Controller](../Manual/class-AnimatorController.md)
via script.  
  
Use this to trigger transitions between states. For example, triggering a death animation by setting an “alive” boolean to false. See documentation on [Animation](../Manual/AnimatorControllerCreation.md) for more information on setting up Animators.  
  
Note: You can identify the parameter by name or by ID number, but the name or ID number must be the same as the parameter you want to change in the AnimatorController.
