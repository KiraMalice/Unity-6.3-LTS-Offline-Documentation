---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-lodBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-lodBias.html"
source_sha256: ff05cdb26c688019d70464973ecf70adf70bc795d72269507f3067cd3d85b5ee
---

# [QualitySettings](QualitySettings.md).lodBias

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static float lodBias;
```

### Description

The multiplier that scales the LOD transition thresholds for all LOD Groups.

This property is a global control that affects how LOD transitions behave across all LOD Groups. The minimum value is 0.1.
Increase the value to delay the transition to lower-quality LODs, to keep higher-detail LODs visible for longer. An increased bias can improve visual fidelity but may lead to higher rendering costs.
Decrease the value to make transitions to lower-quality LODs happen sooner. A decreased bias can reduce rendering costs but may degrade visual fidelity.  
  
**Note**: This property affects only LOD Groups and doesn't influence LOD selection for mesh LOD or other systems.
