---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.html"
source_sha256: e43e4516d9c4759169826bfc09e10fe76d14e819744e9e2bec7046e25a96e16b
---

# AdaptivePerformanceSubsystem

class in
UnityEngine.AdaptivePerformance.Provider

/

Inherits from:[AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase\_3](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.md)

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

A class to define a provider subsystem for Adaptive Performance.

### Properties

| Property | Description |
| --- | --- |
| [ApplicationLifecycle](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.ApplicationLifecycle.md) | Lifecycle of the Subsystem. |
| [Capabilities](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Capabilities.md) | Bitset of supported features. Does not change after startup. |
| [Initialized](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Initialized.md) | Returns if the subsystem is initialized successfully. |
| [PerformanceLevelControl](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.PerformanceLevelControl.md) | Control CPU or GPU performance levels of the device. Can be null if the subsystem does not support controlling CPU/GPU performance levels. Is null when the Feature.PerformanceLevelControl bit is not set in Capabilities. The returned reference does not change after startup. |
| [Stats](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Stats.md) | Generates a human readable string of subsystem internal stats. Optional and only used for development. |
| [Version](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Version.md) | Returns the version of the subsystem implementation. Can be used together with SubsystemDescriptor to identify a subsystem. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AdaptivePerformanceSubsystem](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem-ctor.md) | Main constructor, not used in the subsystem specifically. |

### Public Methods

| Method | Description |
| --- | --- |
| [Update](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Update.md) | To be called once per frame. The returned data structure's fields are populated with the latest available data, according to the supported Capabilities. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [ApplicationLifecycle](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.ApplicationLifecycle.md) | Application lifecycle events to be consumed by subsystem. Can be null if the subsystem does not need special handling on life-cycle events. The returned reference does not change after startup. |
| [Capabilities](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.Capabilities.md) | Bitset of supported features. Does not change after startup. |
| [Initialized](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.Initialized.md) | Returns if the subsystem is initialized successfully. |
| [PerformanceLevelControl](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.PerformanceLevelControl.md) | Control CPU or GPU performance levels of the device. Can be null if the subsystem does not support controlling CPU/GPU performance levels. Is null when the Feature.PerformanceLevelControl bit is not set in Capabilities. The returned reference does not change after startup. |
| [Stats](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.Stats.md) | Generates a human readable string of subsystem internal stats. Optional and only used for development. |
| [Version](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.Version.md) | Returns the version of the subsystem implementation. Can be used together with SubsystemDescriptor to identify a subsystem. |
| [running](SubsystemsImplementation.SubsystemWithProvider-running.md) | Whether or not the subsystem is running.This returns true after Start has been called on the subsystem, and false after Stop is called. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](SubsystemsImplementation.SubsystemWithProvider.Destroy.md) | Destroys this instance of a subsystem.Also unloads all resources acquired during the initialization step. Call this when you no longer need this instance of a subsystem.Note: Once a subsystem is Destroyed, script can still hold a reference but calling a method on it will result in a NullArgumentException. |
| [Start](SubsystemsImplementation.SubsystemWithProvider.Start.md) | Starts an instance of a subsystem.Once the instance is started, the subsystem representing this instance is active and can be interacted with. |
| [Stop](SubsystemsImplementation.SubsystemWithProvider.Stop.md) | Stops an instance of a subsystem.Once the instance is stopped, the subsystem representing this instance is no longer active and should not consume CPU resources. |
