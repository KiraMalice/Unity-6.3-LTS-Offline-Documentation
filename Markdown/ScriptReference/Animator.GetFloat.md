---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetFloat.html"
source_sha256: 65f40b4c6efd36d939f9e42ee45d78b5ddd97f1e7b91200a74638ba79b25b1f0
---

# [Animator](Animator.md).GetFloat

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float GetFloat(string name);
```

## Declaration

```csharp
public float GetFloat(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The parameter name. |
| id | The parameter ID. |

### Returns

**float**
The value of the parameter.

### Description

Returns the value of the given float parameter.

If the float parameter you specify doesn't exist, the float returns as 0.
