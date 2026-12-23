---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IAdaptivePerformance.SupportedFeature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IAdaptivePerformance.SupportedFeature.html"
source_sha256: 5b3813651c3369e5044383e061041b37573a63db90e8ee341cb5cb1dec740c23
---

# [IAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.md).SupportedFeature

## Declaration

```csharp
public bool SupportedFeature(AdaptivePerformance.Provider.Feature feature);
```

### Parameters

| Parameter | Description |
| --- | --- |
| feature | The feature in question. See Provider.Feature. |

### Returns

**bool**
True if the requested feature is supported, false otherwise.

### Description

List of supported Features by the loaded provider. See Provider.Feature.
