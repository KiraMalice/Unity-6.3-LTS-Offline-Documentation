---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprites.Packer.GetAlphaTexturesForAtlas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprites.Packer.GetAlphaTexturesForAtlas.html"
source_sha256: e54cca2c6dc2fdbb353c4a5d3b9d90d92fd168ae0a202ad2a3f3e1b781bd8120
---

# [Packer](Sprites.Packer.md).GetAlphaTexturesForAtlas

## Declaration

```csharp
public static Texture2D[] GetAlphaTexturesForAtlas(string atlasName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| atlasName | Name of the atlas. |

### Description

Returns all alpha atlas textures generated for the specified atlas.

Alpha splits are generated when the textures with alpha are compressed using ETC1 on specific platforms like Android.
