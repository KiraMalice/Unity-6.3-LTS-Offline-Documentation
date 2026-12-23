---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.html"
source_sha256: 75bfb2246131676676ff552d941fe0423f8a1e5b3910744c6e92852e45edc9a9
---

# SimulatorAdaptivePerformanceSubsystem

class in
UnityEditor.AdaptivePerformance.Simulator.Editor

/

Inherits from:[AdaptivePerformance.Provider.AdaptivePerformanceSubsystem](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.md)

## Declaration

```csharp

```

### Description

The subsystem is used for simulating Adaptive Performance in the Editor with the [Device Simulator](https://docs.unity3d.com/Manual/DeviceSimulator.html).
It is also used for Adaptive Performance tests and to simulate Adaptive Performance when it is not available on the hardware you work with.

### Properties

| Property | Description |
| --- | --- |
| [AcceptsPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.AcceptsPerformanceLevel.md) | Required to simulate performance changes. To change AutomaticPerformanceControl, you have to set AcceptsPerformanceLevel to true. See PerformanceDataRecord.PerformanceLevelControlAvailable. |
| [ChangeFlags](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.ChangeFlags.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.ChangeFlags. |
| [CpuPerformanceBoost](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.CpuPerformanceBoost.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.CpuPerformanceBoost. |
| [CpuPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.CpuPerformanceLevel.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.CpuPerformanceLevel. |
| [GpuPerformanceBoost](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.GpuPerformanceBoost.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.GpuPerformanceBoost. |
| [GpuPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.GpuPerformanceLevel.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.GpuPerformanceLevel. |
| [NextCpuFrameTime](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.NextCpuFrameTime.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.CpuFrameTime. |
| [NextGpuFrameTime](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.NextGpuFrameTime.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.GpuFrameTime. |
| [NextOverallFrameTime](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.NextOverallFrameTime.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.OverallFrameTime. |
| [PerformanceMode](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.PerformanceMode.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.PerformanceMode. |
| [TemperatureLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.TemperatureLevel.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.TemperatureLevel. |
| [TemperatureTrend](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.TemperatureTrend.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.TemperatureTrend. |
| [WarningLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.WarningLevel.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.WarningLevel. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetClusterInfo](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SetClusterInfo.md) | Helper for the device simulator to change cluster info settings. Those settings are usually changed by a device directly. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [ApplicationLifecycle](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.ApplicationLifecycle.md) | Lifecycle of the Subsystem. |
| [Capabilities](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Capabilities.md) | Bitset of supported features. Does not change after startup. |
| [Initialized](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Initialized.md) | Returns if the subsystem is initialized successfully. |
| [PerformanceLevelControl](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.PerformanceLevelControl.md) | Control CPU or GPU performance levels of the device. Can be null if the subsystem does not support controlling CPU/GPU performance levels. Is null when the Feature.PerformanceLevelControl bit is not set in Capabilities. The returned reference does not change after startup. |
| [Stats](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Stats.md) | Generates a human readable string of subsystem internal stats. Optional and only used for development. |
| [Version](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Version.md) | Returns the version of the subsystem implementation. Can be used together with SubsystemDescriptor to identify a subsystem. |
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
| [Update](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Update.md) | To be called once per frame. The returned data structure's fields are populated with the latest available data, according to the supported Capabilities. |
| [Update](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.Update.md) | To be called once per frame. The returned data structure's fields are populated with the latest available data, according to the supported Capabilities. |
| [Destroy](SubsystemsImplementation.SubsystemWithProvider.Destroy.md) | Destroys this instance of a subsystem.Also unloads all resources acquired during the initialization step. Call this when you no longer need this instance of a subsystem.Note: Once a subsystem is Destroyed, script can still hold a reference but calling a method on it will result in a NullArgumentException. |
| [Start](SubsystemsImplementation.SubsystemWithProvider.Start.md) | Starts an instance of a subsystem.Once the instance is started, the subsystem representing this instance is active and can be interacted with. |
| [Stop](SubsystemsImplementation.SubsystemWithProvider.Stop.md) | Stops an instance of a subsystem.Once the instance is stopped, the subsystem representing this instance is no longer active and should not consume CPU resources. |
