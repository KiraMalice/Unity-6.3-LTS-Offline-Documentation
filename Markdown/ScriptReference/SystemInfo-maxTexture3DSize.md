---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-maxTexture3DSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-maxTexture3DSize.html"
source_sha256: 4984823aff8534463c679e86b0a4caa4c24a55e6f4a18906efc27fdd29d6ca2e
---

# [SystemInfo](SystemInfo.md).maxTexture3DSize

## Declaration

```csharp
public static int maxTexture3DSize;
```

### Description

Maximum 3D texture size in pixels (Read Only).

The largest 3D texture width, height and depth that your graphics hardware supports.  
  
 Unity only supports textures up to a size of 16384, even if `maxTexture3DSize` returns a larger size.  
  
 You can only create a texture with the maximum size if you have enough memory. For example, to create a 3D texture with a size of 2048 in an uncompressed format such as [TextureFormat.RGBA32](TextureFormat.RGBA32.md), you need 32 gigabytes of memory because the amount of data is 4 bytes per pixel × 2048 x 2048 × 2048.  
  
 Additional resources: [maxTextureSize](SystemInfo-maxTextureSize.md), [Texture3D](Texture3D.md).
