---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor-mipCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor-mipCount.html"
source_sha256: b42950fdf9ef72fdb4422edd4475936bc2c87ee123070c4f41903291fcb659b0
---

# [RenderTextureDescriptor](RenderTextureDescriptor.md).mipCount

## Declaration

```csharp
public int mipCount;
```

### Description

User-defined mipmap count.

Use this property to override the number of mipmaps that will be generated for this render texture. Only supported on devices that return true for [SystemInfo.hasMipMaxLevel](SystemInfo-hasMipMaxLevel.md).
Additional resources: [RenderTextureDescriptor.useMipMap](RenderTextureDescriptor-useMipMap.md).
