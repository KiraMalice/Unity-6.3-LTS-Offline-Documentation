---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-hasMipMaxLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-hasMipMaxLevel.html"
source_sha256: 983ba0ac82ca838691654ffa11e47dda652744d13800f892f3fce31fcba0203e
---

# [SystemInfo](SystemInfo.md).hasMipMaxLevel

## Declaration

```csharp
public static bool hasMipMaxLevel;
```

### Description

Returns true if the GPU supports partial mipmap chains (Read Only).

Some GPUs require that mipmapped textures must contain the full set of mipmaps. Query this flag to determine if partial sets of mipmaps are allowed on the device.
