---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.SpriteImportData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.SpriteImportData.html"
source_sha256: 9f87dd89abcda5f995c70ddaccc83dc80faef444bec2608c79d77b147173071f
---

# SpriteImportData

struct in
UnityEditor.AssetImporters

## Declaration

```csharp

```

### Description

Struct that represents how [Sprite](Sprite.md) asset should be generated when calling [TextureGenerator.GenerateTexture](AssetImporters.TextureGenerator.GenerateTexture.md).

### Properties

| Property | Description |
| --- | --- |
| [alignment](AssetImporters.SpriteImportData-alignment.md) | Pivot value represented by SpriteAlignment. |
| [border](AssetImporters.SpriteImportData-border.md) | Border value for the generated Sprite. |
| [name](AssetImporters.SpriteImportData-name.md) | Name for the generated Sprite. |
| [outline](AssetImporters.SpriteImportData-outline.md) | Sprite Asset creation uses this outline when it generates the Mesh for the Sprite. If this is not given, SpriteImportData.tesselationDetail will be used to determine the mesh detail. |
| [pivot](AssetImporters.SpriteImportData-pivot.md) | Pivot value represented in Vector2. |
| [rect](AssetImporters.SpriteImportData-rect.md) | Position and size of the Sprite in a given texture. |
| [spriteID](AssetImporters.SpriteImportData-spriteID.md) | An identifier given to a Sprite. Use this to identify which data was used to generate that Sprite. |
| [tessellationDetail](AssetImporters.SpriteImportData-tessellationDetail.md) | Controls mesh generation detail. This value will be ignored if SpriteImportData.ouline is provided. |
