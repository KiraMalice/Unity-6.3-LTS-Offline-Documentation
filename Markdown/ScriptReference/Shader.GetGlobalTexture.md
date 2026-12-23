---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalTexture.html"
source_sha256: c7d40044be5e146f70a6f79b180e59dccf53c99d9e8ae92c6c6fb22408afa3b1
---

# [Shader](Shader.md).GetGlobalTexture

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static Texture GetGlobalTexture(string name);
```

## Declaration

```csharp
public static Texture GetGlobalTexture(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global texture property for all shaders previously set using [SetGlobalTexture](Shader.SetGlobalTexture.md).
