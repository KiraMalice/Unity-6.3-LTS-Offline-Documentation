---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainCallbacks.TextureChangedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainCallbacks.TextureChangedCallback.html"
source_sha256: 15689103793144909b09d2aeb6a78a19680afe49649ec8f05f3f5b321851c9d0
---

# [TerrainCallbacks](TerrainCallbacks.md).TextureChangedCallback

## Declaration

```csharp
public delegate void TextureChangedCallback(Terrain terrain,
string textureName,
RectInt texelRegion,
bool synched);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | The Terrain object that references a changed TerrainData asset. |
| textureName | The name of the texture that changed. |
| texelRegion | The region of the Terrain texture that changed, in texel coordinates. |
| synched | Indicates whether the changes were fully synchronized back to CPU memory. |

### Description

Use this delegate type with [textureChanged](TerrainCallbacks-textureChanged.md) to monitor all the changes to Terrain textures.
