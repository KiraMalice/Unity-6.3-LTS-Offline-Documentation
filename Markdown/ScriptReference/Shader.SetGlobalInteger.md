---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalInteger.html"
source_sha256: 12d5fc640391f7ab262e7642b0960039465ee426262f726a4a4c724e5d6b38d4
---

# [Shader](Shader.md).SetGlobalInteger

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalInteger(string name,
int value);
```

## Declaration

```csharp
public static void SetGlobalInteger(int nameID,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Sets a global integer property for all shaders.
