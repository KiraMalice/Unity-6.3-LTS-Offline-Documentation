---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.GetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.GetBool.html"
source_sha256: 566210d617f7b2014c8d2a9cfb0257ed2d79391c8a5ba09a82ecc48a524b6d3f
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).GetBool

## Declaration

```csharp
public bool GetBool(string name);
```

## Declaration

```csharp
public bool GetBool(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The parameter name. |
| id | The parameter ID. |

### Returns

**bool**
The value of the parameter.

### Description

Returns the value of the given boolean parameter.

Return the current state of a bool parameter within the Animator Controller. Use the parameter’s name or ID to search for the appropriate one.
