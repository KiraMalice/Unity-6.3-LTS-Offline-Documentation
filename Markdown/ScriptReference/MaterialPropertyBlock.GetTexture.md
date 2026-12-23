---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetTexture.html"
source_sha256: 8c50bf2138ecf6038641a8ec5d376cfa015e07e6cdb0a6966b870dd4cacc38d9
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetTexture

## Declaration

```csharp
public Texture GetTexture(string name);
```

## Declaration

```csharp
public Texture GetTexture(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a texture from the property block.

Returns null if not found.
