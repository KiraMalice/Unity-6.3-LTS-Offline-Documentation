---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceProfilerStats.EmitScalerDataToProfilerStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceProfilerStats.EmitScalerDataToProfilerStream.html"
source_sha256: 63856d699e2da028840b917c853620efb5acc42c035138ca7cb9caba505c6f3f
---

# [AdaptivePerformanceProfilerStats](AdaptivePerformance.AdaptivePerformanceProfilerStats.md).EmitScalerDataToProfilerStream

## Declaration

```csharp
public static void EmitScalerDataToProfilerStream(string scalerName,
bool enabled,
int overrideLevel,
int currentLevel,
float scale,
bool applied,
int maxLevel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scalerName | The name of the scaler. 320 characters max. |
| enabled | If the scaler is currently enabled. |
| overrideLevel | The override state of the scaler. |
| currentLevel | The current level of the scaler. |
| scale | The actual scale of the scaler. |
| applied | If the scaler is currently applied. |
| maxLevel | The maximum level of the scaler. |

### Description

Adaptive Performance sends scaler data to the profiler each frame. It is collected from multiple places with this method and flushed once with FlushScalerDataToProfilerStream.
