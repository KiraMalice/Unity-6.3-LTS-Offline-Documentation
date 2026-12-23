---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.FSR2CommandInitializationData.GetFlag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.FSR2CommandInitializationData.GetFlag.html"
source_sha256: 3849fbcc21dc53fba3b12da77f362b4617f3c46cb920e73b0227d722a5eb0500
---

# [FSR2CommandInitializationData](AMD.FSR2CommandInitializationData.md).GetFlag

## Declaration

```csharp
public bool GetFlag(AMD.FfxFsr2InitializationFlags flag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flag | The feature flag to get the state from. |

### Returns

**bool**
Indicates whether the feature state is set or unset.

### Description

Helper function. Identifies whether an initialization flag is set or unset. See Also: [FfxFsr2InitializationFlags](AMD.FfxFsr2InitializationFlags.md).
