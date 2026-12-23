---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IAdaptivePerformanceSettings-statsLoggingFrequencyInFrames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IAdaptivePerformanceSettings-statsLoggingFrequencyInFrames.html"
source_sha256: f7035221c9dc3bac6a161574bac1eb241b8c384c06f94a0fd2121a658478ddcc
---

# [IAdaptivePerformanceSettings](AdaptivePerformance.IAdaptivePerformanceSettings.md).statsLoggingFrequencyInFrames

## Declaration

```csharp
public int statsLoggingFrequencyInFrames;
```

### Description

Adjust the frequency in frames at which the application logs frame statistics to the console.
This is only relevant when logging is enabled. See [IDevelopmentSettings.Logging](AdaptivePerformance.IDevelopmentSettings.Logging.md).
This setting can also be controlled after startup using [IDevelopmentSettings.LoggingFrequencyInFrames](AdaptivePerformance.IDevelopmentSettings.LoggingFrequencyInFrames.md).
