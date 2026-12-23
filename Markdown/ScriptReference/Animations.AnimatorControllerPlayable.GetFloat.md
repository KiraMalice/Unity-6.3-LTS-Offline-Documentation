---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.GetFloat.html"
source_sha256: 1e10f0565595dd7e85dbd505f11daa452b00d4ad6cd83500294abc10ea58cbe4
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).GetFloat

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
