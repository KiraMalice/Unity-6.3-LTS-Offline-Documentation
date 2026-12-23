---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-flipbookRows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-flipbookRows.html"
source_sha256: 00911f03122edcc23d7a7e66a11d7b22e16d5e339fb4b13fca7a1c759800b650
---

# [TextureImporterSettings](TextureImporterSettings.md).flipbookRows

## Declaration

```csharp
public int flipbookRows;
```

### Description

The number of rows in the source image for a Texture2DArray or Texture3D.

When Unity imports a texture with a [textureShape](TextureImporterSettings-textureShape.md) of [TextureImporterShape.Texture2DArray](TextureImporterShape.Texture2DArray.md) or [TextureImporterShape.Texture3D](TextureImporterShape.Texture3D.md), it divides the source image into cells. Each cell is imported into its own layer or depth slice of the resulting texture. You can set the number of cells using the [flipbookColumns](TextureImporterSettings-flipbookColumns.md) and [flipbookRows](TextureImporterSettings-flipbookRows.md) settings.
