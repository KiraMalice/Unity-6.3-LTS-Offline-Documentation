---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalVector.html"
source_sha256: b6caced33a4667871348ac82574998e30d1f8ce28b7206db399c1baf13764423
---

# [Shader](Shader.md).GetGlobalVector

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static Vector4 GetGlobalVector(string name);
```

## Declaration

```csharp
public static Vector4 GetGlobalVector(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global vector property for all shaders previously set using [SetGlobalVector](Shader.SetGlobalVector.md).
