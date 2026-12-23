---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-resetResolutionOnWindowResize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-resetResolutionOnWindowResize.html"
source_sha256: c217769a0a41d78553330ca170779942c1907c765a5a7186f43c5ac383a0facf
---

# [PlayerSettings](PlayerSettings.md).resetResolutionOnWindowResize

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool resetResolutionOnWindowResize;
```

### Description

Indicates whether to reset the application's screen resolution when the native window size changes.

When enabled, if the native window size changes, Unity sets the application's screen resolution to match the new native window size. If you set the \*\*Resolution Scaling Mode\*\* Player Setting to \*\*Fixed DPI\*\*, Unity recalculates the resolution based on the \*\*Fixed DPI\*\* Player Setting property.  
  
This property is relevant for iOS and Android devices.
