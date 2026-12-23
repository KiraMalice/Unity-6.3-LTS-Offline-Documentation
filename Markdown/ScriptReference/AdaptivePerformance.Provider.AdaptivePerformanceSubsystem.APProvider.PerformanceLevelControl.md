---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.PerformanceLevelControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.PerformanceLevelControl.html"
source_sha256: 0f637542ba572a453e3eb69dad8cc99c53cf817f095537d44da7a50eaffacd4a
---

# [AdaptivePerformanceSubsystem.APProvider](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.md).PerformanceLevelControl

## Declaration

```csharp
public AdaptivePerformance.Provider.IDevicePerformanceLevelControl PerformanceLevelControl;
```

### Description

Control CPU or GPU performance levels of the device.
Can be null if the subsystem does not support controlling CPU/GPU performance levels.
Is null when the [Feature.PerformanceLevelControl](AdaptivePerformance.Provider.Feature.PerformanceLevelControl.md) bit is not set in [Capabilities](Experimental.GraphView.Capabilities.md).
The returned reference does not change after startup.
