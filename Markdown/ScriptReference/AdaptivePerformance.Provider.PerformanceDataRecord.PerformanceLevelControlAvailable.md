---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.PerformanceLevelControlAvailable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.PerformanceLevelControlAvailable.html"
source_sha256: 1b5ea91fa4f83a39c08e391c9d21e72fe2e2e582f33031d27b02289b294c675e
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).PerformanceLevelControlAvailable

## Declaration

```csharp
public bool PerformanceLevelControlAvailable;
```

### Description

True if =performance levels can currently be controlled manually and aren't controlled by Adaptive Performance or the operating system.
Has changed when [Feature.PerformanceLevelControl](AdaptivePerformance.Provider.Feature.PerformanceLevelControl.md) bit is set in ChangeFlags.
