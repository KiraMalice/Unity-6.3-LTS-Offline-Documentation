---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetInt.html"
source_sha256: b4fb2eb820dffdf27bf3f16ccbd27cf5f5d7198142e6c0c6ec0b1ebbee8ea99a
---

# [Material](Material.md).GetInt

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public int GetInt(string name);
```

## Declaration

```csharp
public int GetInt(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

This method is deprecated. Use [GetFloat](Material.GetFloat.md) or [GetInteger](Material.GetInteger.md) instead.

This function is just an alias to [GetFloat](Material.GetFloat.md) that casts the resulting value to an integer.
