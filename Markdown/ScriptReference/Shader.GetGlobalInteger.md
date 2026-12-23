---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalInteger.html"
source_sha256: 7399c1098b31dfa2788d8db43678c25516182e001fe1d2d2af2e4e056e35033e
---

# [Shader](Shader.md).GetGlobalInteger

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static int GetGlobalInteger(string name);
```

## Declaration

```csharp
public static int GetGlobalInteger(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global integer property for all shaders previously set using [SetGlobalInteger](Shader.SetGlobalInteger.md).
