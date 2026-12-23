---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.TextureGenerator.GenerateTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.TextureGenerator.GenerateTexture.html"
source_sha256: 54ecd9ee756e54f68c5b1aba1de0b3c05986b27ca7613a98bb34ea8f0c452711
---

# [TextureGenerator](AssetImporters.TextureGenerator.md).GenerateTexture

## Declaration

```csharp
public static AssetImporters.TextureGenerationOutput GenerateTexture(AssetImporters.TextureGenerationSettings settings,
NativeArray<Color> colorBuffer);
```

## Declaration

```csharp
public static AssetImporters.TextureGenerationOutput GenerateTexture(AssetImporters.TextureGenerationSettings settings,
NativeArray<Color32> colorBuffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | Settings use for generating [Texture2D](Texture2D.md) and [Sprite](Sprite.md). |
| colorBuffer | Color buffer for generating [Texture2D](Texture2D.md) and [Sprite](Sprite.md). |

### Returns

**TextureGenerationOutput**
Result of the generation.

### Description

Generates [Texture2D](Texture2D.md) and [Sprite](Sprite.md) Assets based on the settings provided.
