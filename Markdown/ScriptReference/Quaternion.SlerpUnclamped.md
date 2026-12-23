---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.SlerpUnclamped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.SlerpUnclamped.html"
source_sha256: b56bd8bfcbc9e52b8feaff088a127aa395aa13f8bca1d171af116871d5b0b855
---

# [Quaternion](Quaternion.md).SlerpUnclamped

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion SlerpUnclamped(Quaternion a,
Quaternion b,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | Start unit quaternion value, returned when t = 0. |
| b | End unit quaternion value, returned when t = 1. |
| t | Interpolation ratio. Value is unclamped. |

### Returns

**Quaternion**
A unit quaternion spherically interpolated between unit quaternions `a` and `b`.

### Description

Spherically linear interpolates between unit quaternions `a` and `b` by t.

Additional resources: [LerpUnclamped](Quaternion.LerpUnclamped.md), [Slerp](Quaternion.Slerp.md).
