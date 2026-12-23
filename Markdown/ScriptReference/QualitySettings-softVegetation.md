---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-softVegetation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-softVegetation.html"
source_sha256: 8281ab5394a2885eccc81463c39fadfc70509268d42dc19900d9cc8e95d2f6b6
---

# [QualitySettings](QualitySettings.md).softVegetation

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static bool softVegetation;
```

### Description

Use a two-pass shader for the vegetation in the terrain engine.

If enabled, vegetation will have smoothed edges, if disabled all plants
will have hard edges but are rendered roughly twice as fast.  
  
Additional resources: [Quality Settings](../Manual/class-QualitySettings.md).
