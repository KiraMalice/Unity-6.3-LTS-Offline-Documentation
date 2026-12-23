---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterPlatformSettings-ignorePlatformSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterPlatformSettings-ignorePlatformSupport.html"
source_sha256: 68600f9f12a8dcdedc49845f228df444775784e0dc37fbb603fa423135c2c066
---

# [TextureImporterPlatformSettings](TextureImporterPlatformSettings.md).ignorePlatformSupport

## Declaration

```csharp
public bool ignorePlatformSupport;
```

### Description

Ignores platform support checks for the selected texture format.

By default, `TextureGenerator` checks if the active build target supports the selected texture format. If you enable this property, `TextureGenerator` ignores that check, and allows you to generate texture data in any format regardless of the currently active build target.
