---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-activeColorSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-activeColorSpace.html"
source_sha256: 78ca0341608c89cdd2038a858385d35f91ee1615d2bbfc39058a3b365a8bc0d1
---

# [QualitySettings](QualitySettings.md).activeColorSpace

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static ColorSpace activeColorSpace;
```

### Description

Active color space (Read Only).

This is the active color space based on player settings ([PlayerSettings.colorSpace](PlayerSettings-colorSpace.md)) and hardware support.
Note that the requested color space might have been different.  
  
Additional resources: [Linear and Gamma rendering](../Manual/LinearLighting.md), [ColorSpace](ColorSpace.md), [desiredColorSpace](QualitySettings-desiredColorSpace.md).
