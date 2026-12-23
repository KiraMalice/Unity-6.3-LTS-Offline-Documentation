---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalMatrix.html"
source_sha256: 88fc41f213a094d96560c51c2eae8d4c7ab2a87f097e6ef5e90b4336414871f5
---

# [Shader](Shader.md).GetGlobalMatrix

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static Matrix4x4 GetGlobalMatrix(string name);
```

## Declaration

```csharp
public static Matrix4x4 GetGlobalMatrix(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global matrix property for all shaders previously set using [SetGlobalMatrix](Shader.SetGlobalMatrix.md).
