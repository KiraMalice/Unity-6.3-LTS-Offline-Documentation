---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.Reinitialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.Reinitialize.html"
source_sha256: 67f7bae986b176d155ff36a02f03762d1c0fcdd80f134132f88030c811bf7f69
---

# [Texture2D](Texture2D.md).Reinitialize

## Declaration

```csharp
public bool Reinitialize(int width,
int height);
```

## Declaration

```csharp
public bool Reinitialize(int width,
int height,
Experimental.Rendering.GraphicsFormat format,
bool hasMipMap);
```

## Declaration

```csharp
public bool Reinitialize(int width,
int height,
TextureFormat format,
bool hasMipMap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The new width of the texture. |
| height | The new height of the texture. |
| format | The new format of the texture. |
| hasMipMap | Whether the texture reserves memory for a full mipmap chain. |

### Returns

**bool**
`true` if the reinitialization was a success.

### Description

Reinitializes a Texture2D, making it possible for you to replace `width`, `height`, `textureformat`, and `graphicsformat` data for that texture.

This action also clears the pixel data associated with the texture from the CPU and GPU.  
  
This function is very similar to the [Texture](Texture.md) constructor, except it works on a Texture object that already exists rather than creating a new one.  
  
It is not possible to reinitialize **Crunched** textures, so if you pass a **Crunched** texture to this method, it returns `false`. See [texture formats](../Manual/texture-compression-formats.md) for more information about compressed and crunched textures.  
  
Call [Apply](Texture2D.Apply.md) to upload the changed pixels to the graphics card.  
  
[Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
`Texture2D.Reinitialize` does not automatically update the [special texture properties](../Manual/SL-PropertiesInPrograms.md) {TextureName}`_TexelSize` and {TextureName}`_HDR`, which Unity sets automatically on shaders and materials that use the texture. After using `Texture2D.Reinitialize`, you should update {TextureName}`_TexelSize` and {TextureName}`_HDR` on your material or shader if you need them.
