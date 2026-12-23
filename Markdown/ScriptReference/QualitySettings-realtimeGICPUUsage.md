---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-realtimeGICPUUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-realtimeGICPUUsage.html"
source_sha256: 69d5ac35b18ae2ff63294c18c40c0ae6a135d63bc3558047bbb56948fc9b4803
---

# [QualitySettings](QualitySettings.md).realtimeGICPUUsage

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static int realtimeGICPUUsage;
```

### Description

How much CPU usage to assign to the final lighting calculations at runtime.

Increase the CPU Usage setting for Realtime GI in the Quality Settings window. If you dedicate more CPU time, then the runtime lighting converges faster. This means that other systems receive less CPU time to do their work.
