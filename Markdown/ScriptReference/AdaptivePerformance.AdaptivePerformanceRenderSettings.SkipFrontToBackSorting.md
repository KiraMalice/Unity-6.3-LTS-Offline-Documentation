---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceRenderSettings.SkipFrontToBackSorting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceRenderSettings.SkipFrontToBackSorting.html"
source_sha256: 0d7f1627150cb10ce62beb57d8eed47800549347f728b5e890ad3fb78b348be2
---

# [AdaptivePerformanceRenderSettings](AdaptivePerformance.AdaptivePerformanceRenderSettings.md).SkipFrontToBackSorting

## Declaration

```csharp
public static bool SkipFrontToBackSorting;
```

### Description

Whether depth-based sorting should be enabled.
When enabled, there is a higher load on the CPU but less rendering overdraw.
When disabled, there is less CPU pressure but more overdraw.
