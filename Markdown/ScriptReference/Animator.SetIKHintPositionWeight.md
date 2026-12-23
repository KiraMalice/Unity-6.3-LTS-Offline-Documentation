---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.SetIKHintPositionWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.SetIKHintPositionWeight.html"
source_sha256: f8ab622893804254aca152309ce18ee4661ee779512c9df23d3509a93fcec480
---

# [Animator](Animator.md).SetIKHintPositionWeight

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void SetIKHintPositionWeight(AvatarIKHint hint,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hint | The AvatarIKHint that is set. |
| value | The translative weight. |

### Description

Sets the translative weight of an IK hint (0 = at the original animation before IK, 1 = at the hint).
