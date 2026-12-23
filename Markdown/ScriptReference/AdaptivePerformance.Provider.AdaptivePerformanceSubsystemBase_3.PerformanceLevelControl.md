---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.PerformanceLevelControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.PerformanceLevelControl.html"
source_sha256: 53e268a03cf81f3f13240d011d79efab1f2b377c7f586d35ecd667b2aea27acd
---

# [AdaptivePerformanceSubsystemBase<T0,T1,T2>](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.md).PerformanceLevelControl

## Declaration

```csharp
public AdaptivePerformance.Provider.IDevicePerformanceLevelControl PerformanceLevelControl;
```

### Description

Control CPU or GPU performance levels of the device.
Can be null if the subsystem does not support controlling CPU/GPU performance levels.
Is null when the [Feature.PerformanceLevelControl](AdaptivePerformance.Provider.Feature.PerformanceLevelControl.md) bit is not set in [Capabilities](Experimental.GraphView.Capabilities.md).
The returned reference does not change after startup.
