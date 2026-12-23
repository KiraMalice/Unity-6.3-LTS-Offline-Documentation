---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-flipbookColumns.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-flipbookColumns.html"
source_sha256: eb277af77d9349c757e7e9552ead64ccb944208f37701d96fae246613008a317
---

# [TextureImporterSettings](TextureImporterSettings.md).flipbookColumns

## Declaration

```csharp
public int flipbookColumns;
```

### Description

The number of columns in the source image for a Texture2DArray or Texture3D.

When Unity imports a texture with a [textureShape](TextureImporterSettings-textureShape.md) of [TextureImporterShape.Texture2DArray](TextureImporterShape.Texture2DArray.md) or [TextureImporterShape.Texture3D](TextureImporterShape.Texture3D.md), it divides the source image into cells. Each cell is imported into its own layer or depth slice of the resulting texture. You can set the number of cells using the [flipbookColumns](TextureImporterSettings-flipbookColumns.md) and [flipbookRows](TextureImporterSettings-flipbookRows.md) settings.
