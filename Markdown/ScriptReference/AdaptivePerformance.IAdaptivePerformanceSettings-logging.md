---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IAdaptivePerformanceSettings-logging.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IAdaptivePerformanceSettings-logging.html"
source_sha256: e8921d7bb080dde09fe330dd27b9cf06999a33ce5ade7cf17957d065eabecad2
---

# [IAdaptivePerformanceSettings](AdaptivePerformance.IAdaptivePerformanceSettings.md).logging

## Declaration

```csharp
public bool logging;
```

### Description

Control debug logging.
This setting only affects development builds. All logging is disabled in release builds.
This setting can also be controlled after startup using [IDevelopmentSettings.Logging](AdaptivePerformance.IDevelopmentSettings.Logging.md).
Logging is disabled by default.
