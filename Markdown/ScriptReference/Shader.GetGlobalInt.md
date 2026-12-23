---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalInt.html"
source_sha256: c18d018180c1cbde4e38c289127d8c06bf65f70fb5937442f0969b624a3161eb
---

# [Shader](Shader.md).GetGlobalInt

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static int GetGlobalInt(string name);
```

## Declaration

```csharp
public static int GetGlobalInt(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

This method is deprecated. Use [GetGlobalFloat](Shader.GetGlobalFloat.md) or [GetGlobalInteger](Shader.GetGlobalInteger.md) instead.

Calling this method is equivalent to calling [GetGlobalFloat](Shader.GetGlobalFloat.md) and casting the returned value to integer.
Additional resources: [GetGlobalFloat](Shader.GetGlobalFloat.md), [GetGlobalInteger](Shader.GetGlobalInteger.md).
