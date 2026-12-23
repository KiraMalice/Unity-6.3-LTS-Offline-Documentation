---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalFloat.html"
source_sha256: 9e2d90fd9a5ada35d9046ee55123188dc4484ebb9d0a753028d12f25aae93125
---

# [Shader](Shader.md).GetGlobalFloat

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static float GetGlobalFloat(string name);
```

## Declaration

```csharp
public static float GetGlobalFloat(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global float property for all shaders previously set using [SetGlobalFloat](Shader.SetGlobalFloat.md).
