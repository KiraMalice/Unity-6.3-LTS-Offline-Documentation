---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.Resize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.Resize.html"
source_sha256: 99092e556ee140c6867187abd21d3e8e36f45d20cf9b608d86a9793205693b70
---

**Method group is Obsolete**

# [Texture2D](Texture2D.md).Resize

## Declaration

```csharp
Obsolete 


public bool Resize(int width,
int height,
TextureFormat format,
bool hasMipMap);
```

### Description

Resizes the texture.

Obsolete: Use [Texture2D.Reinitialize](Texture2D.Reinitialize.md) instead.  
  
Changes size of texture to `width` by `height`, format to `textureFormat` and optionally creates mipmaps.
After resizing, texture pixels will be undefined. This function is very similar to the texture constructor,
except it works on existing texture object.  
  
Call [Apply](Texture2D.Apply.md) to actually upload the changed pixels to the graphics card.  
  
[Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
Note that Resize does not automatically update the [special texture properties](../Manual/SL-PropertiesInPrograms.md) {TextureName}`_TexelSize` and {TextureName}`_HDR` that are set automatically on shaders and materials that use the texture. After using Resize, you should update these properties manually on your material/shader if you need them.

---

## Declaration

```csharp
Obsolete 


public bool Resize(int width,
int height);
```

### Description

Resizes the texture.

Changes size of texture to `width` by `height`.
After resizing, texture pixels will be undefined. This function is very similar to texture constructor,
except it works on existing texture object.  
  
Call [Apply](Texture2D.Apply.md) to actually upload the changed pixels to the graphics card.  
  
[Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
Note that Resize does not automatically update the [special texture properties](../Manual/SL-PropertiesInPrograms.md) {TextureName}`_TexelSize` and {TextureName}`_HDR` that are set automatically on shaders and materials that use the texture. After using Resize, you should update these properties manually on your material/shader if you need them.
