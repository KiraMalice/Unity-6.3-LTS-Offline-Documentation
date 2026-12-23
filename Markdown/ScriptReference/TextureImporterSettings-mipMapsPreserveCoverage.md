---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-mipMapsPreserveCoverage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-mipMapsPreserveCoverage.html"
source_sha256: c66568e8a4e671d965ef6f973568ba1c5a5d99a3c341367786c5b1c7d9fd8ebe
---

# [TextureImporterSettings](TextureImporterSettings.md).mipMapsPreserveCoverage

## Declaration

```csharp
public bool mipMapsPreserveCoverage;
```

### Description

Enables or disables coverage-preserving alpha mipmapping.

Enable this to rescale the alpha values of computed mipmaps so coverage is preserved. This means a higher percentage of pixels passes the alpha test and lower mipmap levels do not become more transparent. This is disabled by default (set to false).
