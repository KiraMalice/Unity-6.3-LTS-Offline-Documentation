---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureMipmapLimitSettings-limitBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureMipmapLimitSettings-limitBias.html"
source_sha256: 579bda3357fdf618708da63f2c5bc0b491fc45912f5130bd0c795144fa71a3ea
---

# [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md).limitBias

## Declaration

```csharp
public int limitBias;
```

### Description

The new value to apply on top of the global texture mipmap limit. Can act as an offset (default) or an override to it.

By default, this is equal to `0`.  
  
If [limitBiasMode](TextureMipmapLimitSettings-limitBiasMode.md) is set to [TextureMipmapLimitBiasMode.OffsetGlobalLimit](TextureMipmapLimitBiasMode.OffsetGlobalLimit.md), `limitBias` acts as an offset to the current quality level's [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md). For example, if the global texture mipmap limit is `1` (half size) and `limitBias` is also `1`, the final combined value for textures that are affected by these settings is `2`. (quarter size)  
  
If [limitBiasMode](TextureMipmapLimitSettings-limitBiasMode.md) is set to [TextureMipmapLimitBiasMode.OverrideGlobalLimit](TextureMipmapLimitBiasMode.OverrideGlobalLimit.md), `limitBias` ignores the global texture mipmap limit and acts as an override. For example, if [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md) is `2` (quarter size), and `limitBias` is `0` (full resolution), the final combined value for textures that are affected by these settings is `0` (full resolution).  
  
Additional resources: [limitBiasMode](TextureMipmapLimitSettings-limitBiasMode.md), [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md).
