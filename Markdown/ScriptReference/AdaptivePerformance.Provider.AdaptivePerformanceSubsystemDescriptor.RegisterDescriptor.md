---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystemDescriptor.RegisterDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystemDescriptor.RegisterDescriptor.html"
source_sha256: 2dcfd47124de525ef045e6c73fb6afbc410e9b70d5003767123e660c64e7a4c6
---

# [AdaptivePerformanceSubsystemDescriptor](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemDescriptor.md).RegisterDescriptor

## Declaration

```csharp
public static AdaptivePerformance.Provider.AdaptivePerformanceSubsystemDescriptor RegisterDescriptor(AdaptivePerformance.Provider.AdaptivePerformanceSubsystemDescriptor.Cinfo cinfo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cinfo | Pass in the information about the subsystem. |

### Returns

**AdaptivePerformanceSubsystemDescriptor**
Returns an active subsystem descriptor.

### Description

Register the subsystem with the subsystem registry and make it available to use during runtime.
