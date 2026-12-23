---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-mipMapsPreserveCoverage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-mipMapsPreserveCoverage.html"
source_sha256: e2e460da28084ebfd45fce92b1f2029cca3bc7cc0626ce6a9adbf4ad6398473a
---

# [TextureImporter](TextureImporter.md).mipMapsPreserveCoverage

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool mipMapsPreserveCoverage;
```

### Description

Enables or disables coverage-preserving alpha mipmapping.

Enable this to rescale the alpha values of computed mipmaps so coverage is preserved. This means a higher percentage of pixels passes the alpha test and lower mipmap levels do not become more transparent. This is disabled by default (set to false).
