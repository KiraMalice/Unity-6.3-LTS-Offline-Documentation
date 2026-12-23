---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-maxCubemapSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-maxCubemapSize.html"
source_sha256: e856579e9302c0d350e46eccdaa25a087518e2f31c9010a5fbd1131c8e8032eb
---

# [SystemInfo](SystemInfo.md).maxCubemapSize

## Declaration

```csharp
public static int maxCubemapSize;
```

### Description

Maximum cubemap texture size in pixels (Read Only).

The largest cubemap texture width and height that your graphics hardware supports.  
  
 Unity only supports textures up to a size of 16384, even if `maxCubemapSize` returns a larger size.  
  
 You can only create a texture with the maximum size if you have enough memory. For example, to create a cubemap with a size of 16384 in an uncompressed format such as [TextureFormat.RGBA32](TextureFormat.RGBA32.md), you need 6 gigabytes of memory because the amount of data is 4 bytes per pixel × 6 textures × 16384 x 16384.
