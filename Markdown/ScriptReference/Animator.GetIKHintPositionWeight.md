---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetIKHintPositionWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetIKHintPositionWeight.html"
source_sha256: b854f0d178b80c079821227e74c2237ad2e093296ea04033e4cd22b980045d18
---

# [Animator](Animator.md).GetIKHintPositionWeight

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float GetIKHintPositionWeight(AvatarIKHint hint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hint | The AvatarIKHint that is queried. |

### Returns

**float**
Return translative weight.

### Description

Gets the translative weight of an IK Hint (0 = at the original animation before IK, 1 = at the hint).
