---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IAdaptivePerformance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IAdaptivePerformance.html"
source_sha256: f552d1494e4ce932192a86d94c77a0edbe01fc7d0aeebe07ba1b9e6403f2ed95
---

# IAdaptivePerformance

interface in
UnityEngine.AdaptivePerformance

## Declaration

```csharp

```

### Description

The main interface to access Adaptive Performance.
None of the properties in this interface change after startup.
This means the references returned by the properties may be cached by the user.

### Properties

| Property | Description |
| --- | --- |
| [Active](AdaptivePerformance.IAdaptivePerformance.Active.md) | Returns true if Adaptive Performance was initialized and is actively running, false otherwise. This means that Adaptive Performance is enabled in StartupSettings. |
| [DevelopmentSettings](AdaptivePerformance.IAdaptivePerformance.DevelopmentSettings.md) | Access to development (logging) settings. |
| [DevicePerformanceControl](AdaptivePerformance.IAdaptivePerformance.DevicePerformanceControl.md) | Control CPU and GPU performance of the device. |
| [Indexer](AdaptivePerformance.IAdaptivePerformance.Indexer.md) | Access to the Indexer system. See AdaptivePerformanceIndexer |
| [Initialized](AdaptivePerformance.IAdaptivePerformance.Initialized.md) | Returns true if Adaptive Performance was initialized successfully, false otherwise. This means that Adaptive Performance is enabled in StartupSettings and the application runs on a device that supports Adaptive Performance. |
| [PerformanceModeStatus](AdaptivePerformance.IAdaptivePerformance.PerformanceModeStatus.md) | Access performance mode status information of the device. |
| [PerformanceStatus](AdaptivePerformance.IAdaptivePerformance.PerformanceStatus.md) | Access performance status information of the device and your application. |
| [Settings](AdaptivePerformance.IAdaptivePerformance.Settings.md) | Access to the Settings. See IAdaptivePerformanceSettings. |
| [Subsystem](AdaptivePerformance.IAdaptivePerformance.Subsystem.md) | Access to the active Subsystem. See Provider.AdaptivePerformanceSubsystem. |
| [ThermalStatus](AdaptivePerformance.IAdaptivePerformance.ThermalStatus.md) | Access thermal status information of the device. |

### Public Methods

| Method | Description |
| --- | --- |
| [DeinitializeAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.DeinitializeAdaptivePerformance.md) | Stops Adaptive Performance (if still running) and initiates the tear down process. When this completes successfully, Initialized will be false. |
| [InitializeAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.InitializeAdaptivePerformance.md) | Initiates the initialization process for Adaptive Performance by attempting to initialize the loaders. When this completes successfully, Initialized will be true. Adaptive Performance can now be started by calling the StartAdaptivePerformance method. |
| [StartAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.StartAdaptivePerformance.md) | Attempts to start Adaptive Performance by requesting the active loader and all subsystems to start. When this completes successfully, Active will be true. |
| [StopAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.StopAdaptivePerformance.md) | Attempts to stop Adaptive Performance by requesting the active loader and all subsystems to stop. When this completes successfully, Active will be false. |
| [SupportedFeature](AdaptivePerformance.IAdaptivePerformance.SupportedFeature.md) | List of supported Features by the loaded provider. See Provider.Feature. |
