---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.SetLookAtWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.SetLookAtWeight.html"
source_sha256: 1ca41aeebca4c4ee4d993bdfc87447ad7bee4ad034b43db8190e4caea851abcf
---

# [Animator](Animator.md).SetLookAtWeight

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void SetLookAtWeight(float weight);
```

## Declaration

```csharp
public void SetLookAtWeight(float weight,
float bodyWeight);
```

## Declaration

```csharp
public void SetLookAtWeight(float weight,
float bodyWeight,
float headWeight);
```

## Declaration

```csharp
public void SetLookAtWeight(float weight,
float bodyWeight,
float headWeight,
float eyesWeight);
```

## Declaration

```csharp
public void SetLookAtWeight(float weight,
float bodyWeight = 0.0f,
float headWeight = 1.0f,
float eyesWeight = 0.0f,
float clampWeight = 0.5f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| weight | (0-1) the global weight of the LookAt, multiplier for other parameters. |
| bodyWeight | (0-1) determines how much the body is involved in the LookAt. |
| headWeight | (0-1) determines how much the head is involved in the LookAt. |
| eyesWeight | (0-1) determines how much the eyes are involved in the LookAt. |
| clampWeight | (0-1) 0.0 means the character is unrestrained in motion. 1.0 means the character is clamped (look at becomes impossible). 0.5 means the character is able to move on half of the possible range (180 degrees). |

### Description

Set look at weights.
