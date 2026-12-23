---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.html"
source_sha256: e8e24b1d358d577fecdcde756f328a1c31ab076a22eae7ce4bd3a2f7882eee03
---

# APProvider

class in
UnityEngine.AdaptivePerformance.Provider

/

Inherits from:[SubsystemsImplementation.SubsystemProvider](SubsystemsImplementation.SubsystemProvider.md)

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

An abstract class to be implemented by providers of this subsystem.

### Properties

| Property | Description |
| --- | --- |
| [ApplicationLifecycle](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.ApplicationLifecycle.md) | Application lifecycle events to be consumed by subsystem. Can be null if the subsystem does not need special handling on life-cycle events. The returned reference does not change after startup. |
| [Capabilities](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.Capabilities.md) | Bitset of supported features. Does not change after startup. |
| [Initialized](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.Initialized.md) | Returns if the subsystem is initialized successfully. |
| [PerformanceLevelControl](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.PerformanceLevelControl.md) | Control CPU or GPU performance levels of the device. Can be null if the subsystem does not support controlling CPU/GPU performance levels. Is null when the Feature.PerformanceLevelControl bit is not set in Capabilities. The returned reference does not change after startup. |
| [running](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider-running.md) | Returns if the subsystem is running. |
| [Stats](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.Stats.md) | Generates a human readable string of subsystem internal stats. Optional and only used for development. |
| [Version](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.Version.md) | Returns the version of the subsystem implementation. Can be used together with SubsystemDescriptor to identify a subsystem. |

### Public Methods

| Method | Description |
| --- | --- |
| [Update](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.Update.md) | To be called once per frame. The returned data structure's fields are populated with the latest available data, according to the supported Capabilities. |

### Inherited Members
