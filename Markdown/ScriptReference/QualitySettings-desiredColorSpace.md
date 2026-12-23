---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-desiredColorSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-desiredColorSpace.html"
source_sha256: 33478845e27f45636d1e6cb99cdf5782ce0a552e227c47f0da9929925fc4bb12
---

# [QualitySettings](QualitySettings.md).desiredColorSpace

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static ColorSpace desiredColorSpace;
```

### Description

Desired color space (Read Only).

This is the desired color space based on player settings ([PlayerSettings.colorSpace](PlayerSettings-colorSpace.md)). Note that if the platform
or hardware does not support the given color space, the actually used color space might end up being
different. Use [activeColorSpace](QualitySettings-activeColorSpace.md) to check for that.  
  
Additional resources: [Linear and Gamma rendering](../Manual/LinearLighting.md), [ColorSpace](ColorSpace.md), [activeColorSpace](QualitySettings-activeColorSpace.md).
