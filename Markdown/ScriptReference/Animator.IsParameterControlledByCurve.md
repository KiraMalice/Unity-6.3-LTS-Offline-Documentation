---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.IsParameterControlledByCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.IsParameterControlledByCurve.html"
source_sha256: 98851117b47acd9524503f364ebd55295eb45a5d465bf5a3b7f69b5d6b69dc6e
---

# [Animator](Animator.md).IsParameterControlledByCurve

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public bool IsParameterControlledByCurve(string name);
```

## Declaration

```csharp
public bool IsParameterControlledByCurve(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The parameter name. |
| id | The parameter ID. |

### Returns

**bool**
True if the parameter is controlled by a curve, false otherwise.

### Description

Returns true if the parameter is controlled by a curve, false otherwise.
