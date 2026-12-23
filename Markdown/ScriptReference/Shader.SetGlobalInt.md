---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalInt.html"
source_sha256: ffd513b0eed5b3187895537cdbbd5a173fb5932d9963de1b40d799ed1b2d46d7
---

# [Shader](Shader.md).SetGlobalInt

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalInt(string name,
int value);
```

## Declaration

```csharp
public static void SetGlobalInt(int nameID,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

This method is deprecated. Use [SetGlobalFloat](Shader.SetGlobalFloat.md) or [SetGlobalInteger](Shader.SetGlobalInteger.md) instead.

Internally float and integer shader properties are treated exactly the same, so this function is just an alias to [SetGlobalFloat](Shader.SetGlobalFloat.md).
