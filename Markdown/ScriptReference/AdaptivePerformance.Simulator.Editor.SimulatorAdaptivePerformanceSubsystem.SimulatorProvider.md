---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.html"
source_sha256: ff9e3575e9cd7943766228cbe232f7e23632d1b7361e5ec08fe301632ac26df5
---

# SimulatorProvider

class in
UnityEditor.AdaptivePerformance.Simulator.Editor

/

Inherits from:[AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.md)

  

Implements interfaces:[IApplicationLifecycle](AdaptivePerformance.Provider.IApplicationLifecycle.md), [IDevicePerformanceLevelControl](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.md)

## Declaration

```csharp

```

### Description

The Simulator Provider controls Subsystems needed to access Adaptive Performance features and the systems lifecycle.

### Properties

| Property | Description |
| --- | --- |
| [AcceptsPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.AcceptsPerformanceLevel.md) | Required to simulate performance changes. To change AutomaticPerformanceControl, you have to set AcceptsPerformanceLevel to true. See PerformanceDataRecord.PerformanceLevelControlAvailable. |
| [ApplicationLifecycle](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.ApplicationLifecycle.md) | Returns the application lifecycle. |
| [Capabilities](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.Capabilities.md) | Returns the capabilities of the provider. |
| [ChangeFlags](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.ChangeFlags.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.ChangeFlags. |
| [CpuPerformanceBoost](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.CpuPerformanceBoost.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.CpuPerformanceBoost. |
| [CpuPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.CpuPerformanceLevel.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.CpuPerformanceLevel. |
| [GpuPerformanceBoost](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.GpuPerformanceBoost.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.GpuPerformanceBoost. |
| [GpuPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.GpuPerformanceLevel.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.GpuPerformanceLevel. |
| [Initialized](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.Initialized.md) | Returns the initialization status of the system. |
| [MaxCpuPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.MaxCpuPerformanceLevel.md) | See IDevicePerformanceLevelControl.MaxCpuPerformanceLevel. |
| [MaxGpuPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.MaxGpuPerformanceLevel.md) | See IDevicePerformanceLevelControl.MaxGpuPerformanceLevel. |
| [NextCpuFrameTime](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.NextCpuFrameTime.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.CpuFrameTime. |
| [NextGpuFrameTime](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.NextGpuFrameTime.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.GpuFrameTime. |
| [NextOverallFrameTime](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.NextOverallFrameTime.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.OverallFrameTime. |
| [PerformanceLevelControl](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.PerformanceLevelControl.md) | Returns the performance level control. |
| [PerformanceMode](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.PerformanceMode.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.PerformanceMode. |
| [Stats](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.Stats.md) | Returns the stats of the provider. |
| [TemperatureLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.TemperatureLevel.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.TemperatureLevel. |
| [TemperatureTrend](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.TemperatureTrend.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.TemperatureTrend. |
| [Version](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.Version.md) | The current version of the Device Simulator Adaptive Performance Subsystem. Matches the version of the Adaptive Performance Subsystem. See AdaptivePerformanceSubsystem.Version. |
| [WarningLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.WarningLevel.md) | This property is a wrapper around an internal PerformanceDataRecord object. For more details, see PerformanceDataRecord.WarningLevel. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SimulatorAdaptivePerformanceSubsystem.SimulatorProvider](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider-ctor.md) | Main constructor, used to initialize the provider capabilities. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplicationPause](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.ApplicationPause.md) | Callback that is called when the application goes into a pause state. |
| [ApplicationResume](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.ApplicationResume.md) | Callback that is called when the application resumes after being paused. |
| [Destroy](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.Destroy.md) | Cleanup when the subsystem object is destroyed. |
| [EnableCpuBoost](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.EnableCpuBoost.md) | Enable the boost mode for the CPU. |
| [EnableGpuBoost](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.EnableGpuBoost.md) | Enable the boost mode for the GPU. |
| [SetClusterInfo](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.SetClusterInfo.md) | Helper for the device simulator to change cluster info settings. Those settings are usually changed by a device directly. |
| [SetPerformanceLevel](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.SetPerformanceLevel.md) | Set the performance level for both the CPU and GPU. |
| [Start](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.Start.md) | Perform initialization of the subsystem. |
| [Stop](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.Stop.md) | Stop running the subsystem. |
| [Update](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.Update.md) | Update current results and flags. |

### Protected Methods

| Method | Description |
| --- | --- |
| [TryInitialize](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.TryInitialize.md) | Simulator subsystem try to initialize initializes successfully. |

### Inherited Members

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
