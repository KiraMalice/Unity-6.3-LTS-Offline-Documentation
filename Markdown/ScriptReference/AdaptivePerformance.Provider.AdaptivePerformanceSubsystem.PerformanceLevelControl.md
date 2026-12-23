---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.PerformanceLevelControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.PerformanceLevelControl.html"
source_sha256: 7fea5ca258f68cc2aca493ace5a6270b7104083d9efdaa033688cf23845de53e
---

# [AdaptivePerformanceSubsystem](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.md).PerformanceLevelControl

## Declaration

```csharp
public AdaptivePerformance.Provider.IDevicePerformanceLevelControl PerformanceLevelControl;
```

### Description

Control CPU or GPU performance levels of the device.
Can be null if the subsystem does not support controlling CPU/GPU performance levels.
Is null when the [Feature.PerformanceLevelControl](AdaptivePerformance.Provider.Feature.PerformanceLevelControl.md) bit is not set in [Capabilities](Experimental.GraphView.Capabilities.md).
The returned reference does not change after startup.
