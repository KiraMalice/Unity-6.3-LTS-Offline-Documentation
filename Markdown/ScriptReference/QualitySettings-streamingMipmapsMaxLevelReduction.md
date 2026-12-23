---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-streamingMipmapsMaxLevelReduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-streamingMipmapsMaxLevelReduction.html"
source_sha256: 583f07c8c387ec4af21b9ec9369bf07e01973ef84921a72bba5304b50d212ce3
---

# [QualitySettings](QualitySettings.md).streamingMipmapsMaxLevelReduction

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static int streamingMipmapsMaxLevelReduction;
```

### Description

The maximum number of mipmap levels to discard for each texture.

This is also used as the number of mipmaps to discard the first time the texture is loaded, before texture streaming begins to bring in the desired mipmap levels based on camera calculations.
