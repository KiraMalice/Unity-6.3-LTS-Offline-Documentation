---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-maxTextureArraySlices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-maxTextureArraySlices.html"
source_sha256: 748cea1fe9636c343a6c36e7b3d569cfca8628f89225045ba2931f14792ec384
---

# [SystemInfo](SystemInfo.md).maxTextureArraySlices

## Declaration

```csharp
public static int maxTextureArraySlices;
```

### Description

Maximum number of slices in a Texture array (Read Only).

This is the largest Texture array size that your graphics hardware supports. Even if a GPU supports
a large Texture array size, it might not have enough memory to create it. For example, 256 slices of 2048x2048x256 2D Texture images at 32 bits per pixel requires 4 gigabytes of data to create.  
  
 Additional resources: [maxTextureSize](SystemInfo-maxTextureSize.md), [Texture2DArray](Texture2DArray.md).
