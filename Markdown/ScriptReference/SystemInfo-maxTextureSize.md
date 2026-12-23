---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-maxTextureSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-maxTextureSize.html"
source_sha256: 5809b6675d53168c8ffd838b47e874c34e7986759ed7d692867c5da07ddd8f1e
---

# [SystemInfo](SystemInfo.md).maxTextureSize

## Declaration

```csharp
public static int maxTextureSize;
```

### Description

Maximum texture size in pixels (Read Only).

The largest texture width and height that your graphics hardware supports.  
  
 Unity only supports textures up to a size of 16384, even if `maxTextureSize` returns a larger size.  
  
 You can only create a texture with the maximum size if you have enough memory. For example, you need 1 gigabyte of memory to create a texture with a size of 16384, because the amount of data is 4 bytes per pixel × 16384 × 16384.
