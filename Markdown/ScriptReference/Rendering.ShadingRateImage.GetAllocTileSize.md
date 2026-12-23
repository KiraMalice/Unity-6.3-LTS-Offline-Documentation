---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadingRateImage.GetAllocTileSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadingRateImage.GetAllocTileSize.html"
source_sha256: 696db8ff2406ebdc41a4cf3febf64809edd926c2c9b37d8edc21d7fbd210a9ac
---

# [ShadingRateImage](Rendering.ShadingRateImage.md).GetAllocTileSize

## Declaration

```csharp
public static Vector2Int GetAllocTileSize(Vector2Int pixelSize);
```

## Declaration

```csharp
public static Vector2Int GetAllocTileSize(int pixelWidth,
int pixelHeight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pixelSize | Pixel size. |
| pixelWidth | Width in pixels. |
| pixelHeight | Height in pixels. |

### Returns

**Vector2Int**
Tile size matching the given pixel size.

### Description

Returns the tile size based on the given pixel size.
