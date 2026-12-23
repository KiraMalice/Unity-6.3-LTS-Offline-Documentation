---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings.ApplyTextureType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings.ApplyTextureType.html"
source_sha256: 0a20351b3cec7096a66d5ac6bd2c16d1b4974357341fe4081111843fda82d686
---

# [TextureImporterSettings](TextureImporterSettings.md).ApplyTextureType

## Declaration

```csharp
Obsolete 


public void ApplyTextureType(TextureImporterType type,
bool applyAll);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | Texture type. See [TextureImporterType](TextureImporterType.md). |
| applyAll | If `false`, change only specific properties. Exactly which, depends on *type*. |

### Description

Configure parameters to import a texture for a purpose of *type*, as described [here](TextureImporterType.md).
