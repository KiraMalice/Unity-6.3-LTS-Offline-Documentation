---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.SetFloat.html"
source_sha256: edb192278c3978aaf2ceb509bddee51b21ad49fb20804474b8eed52ca99962a6
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).SetFloat

## Declaration

```csharp
public void SetFloat(string name,
float value);
```

## Declaration

```csharp
public void SetFloat(int id,
float value);
```

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The parameter name. |
| id | The parameter ID. |
| value | The new parameter value. |
| dampTime | The damper total time. |
| deltaTime | The delta time to give to the damper. |

### Description

Send float values to the AnimatorController to affect transitions.

Use SetFloat in a script to send float values to the AnimatorController in order to activate transitions. In the AnimatorController, define what values affect how certain animations transition. This is useful in various situations, especially in animation cycles such as movement animations where you might require the character to walk or run depending on the button pressure applied.
