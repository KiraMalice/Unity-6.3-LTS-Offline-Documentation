---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.AdaptivePerformanceModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.AdaptivePerformanceModule.html"
source_sha256: 466225142ff0308d77e0321edcc99e16dcaf794a1c8599a61813e792542ae7ce
---

# UnityEngine.AdaptivePerformanceModule

## Declaration

```csharp

```

### Description

Adaptive Performance is a built-in module that allows users to adjust settings based on performance metrics.

### Classes

| Class | Description |
| --- | --- |
| [AdaptiveBatching](AdaptivePerformance.AdaptiveBatching.md) | A scaler used by AdaptivePerformanceIndexer to control if dynamic batching is enabled. |
| [AdaptiveDecals](AdaptivePerformance.AdaptiveDecals.md) | A scaler used by AdaptivePerformanceIndexer to adjust the view distance of decals. |
| [AdaptiveFramerate](AdaptivePerformance.AdaptiveFramerate.md) | A scaler used by AdaptivePerformanceIndexer to adjust the application update rate using Application.targetFrameRate. |
| [AdaptiveLayerCulling](AdaptivePerformance.AdaptiveLayerCulling.md) | A scaler used by AdaptivePerformanceIndexer for adjusting layer culling distances. |
| [AdaptiveLOD](AdaptivePerformance.AdaptiveLOD.md) | A scaler used by AdaptivePerformanceIndexer for adjusting at what distance LODs are switched. |
| [AdaptiveLut](AdaptivePerformance.AdaptiveLut.md) | A scaler used by AdaptivePerformanceIndexer to adjust the size of the palette used for color grading in URP. |
| [AdaptiveMSAA](AdaptivePerformance.AdaptiveMSAA.md) | A scaler used by AdaptivePerformanceIndexer to adjust the level of antialiasing. |
| [AdaptivePerformanceConfigurationDataAttribute](AdaptivePerformance.AdaptivePerformanceConfigurationDataAttribute.md) | This attribute is used to tag classes as providing build settings support for an Adaptive Performance provider. The unified setting system will present the settings as an inspectable object in the Project Settings window using the built-in inspector UI. The implementor of the settings is able to create their own custom UI and the Project Settings system will use that UI in place of the build-in one in the Inspector. See the Extending the Editor page in the Unity Manual for more information. |
| [AdaptivePerformanceGeneralSettings](AdaptivePerformance.AdaptivePerformanceGeneralSettings.md) | A ScriptableObject that contains global settings applicable to all Adaptive Performance providers. |
| [AdaptivePerformanceIndexer](AdaptivePerformance.AdaptivePerformanceIndexer.md) | Higher level implementation of Adaptive performance that tracks performance and thermal states of the device and provides them to AdaptivePerformanceScaler which use the information to increase or decrease performance levels. System acts as AdaptivePerformanceScaler manager and handles the lifetime of the scalers in the scenes. |
| [AdaptivePerformanceIndexerSettings](AdaptivePerformance.AdaptivePerformanceIndexerSettings.md) | Settings of indexer system. |
| [AdaptivePerformanceLoader](AdaptivePerformance.AdaptivePerformanceLoader.md) | Adaptive Performance Loader abstract class used as a base class for specific provider implementations. Providers should implement subclasses of this to provide specific initialization and management implementations that make sense for their supported scenarios and needs. |
| [AdaptivePerformanceLoaderHelper](AdaptivePerformance.AdaptivePerformanceLoaderHelper.md) | Adaptive Performance Loader abstract subclass used as a base class for specific provider implementations. Class provides some helper logic that can be used to handle subsystem handling in a typesafe manner, reducing potential boilerplate code. |
| [AdaptivePerformanceManagerSettings](AdaptivePerformance.AdaptivePerformanceManagerSettings.md) | Class to handle active loader and subsystem management for Adaptive Performance. This class is to be added as a ScriptableObject asset in your project and should only be referenced by an AdaptivePerformanceGeneralSettings instance for its use. Given a list of loaders, it will attempt to load each loader in the given order. Unity will use the first loader that is successful and ignore all remaining loaders. The successful loader is accessible through the activeLoader property on the manager. Depending on configuration, the AdaptivePerformanceGeneralSettings instance will automatically manage the active loader at the correct points in the application lifecycle. You can override certain points in the active loader lifecycle and manually manage them by toggling the AdaptivePerformanceManagerSettings.automaticLoading and AdaptivePerformanceManagerSettings.automaticRunning properties. Disabling AdaptivePerformanceManagerSettings.automaticLoading implies that you are responsible for the full lifecycle of the Adaptive Performance session normally handled by the AdaptivePerformanceGeneralSettings instance. Setting this to false also sets AdaptivePerformanceManagerSettings.automaticRunning to false. Disabling AdaptivePerformanceManagerSettings.automaticRunning only implies that you are responsible for starting and stopping the activeLoader through the StartSubsystems and StopSubsystems APIs. Unity executes atomatic lifecycle management as follows: " OnEnable calls InitializeLoader internally. The loader list will be iterated over and the first successful loader will be set as the active loader. " Start calls StartSubsystems internally. Ask the active loader to start all subsystems. " OnDisable calls StopSubsystems internally. Ask the active loader to stop all subsystems. " OnDestroy calls DeinitializeLoader internally. Deinitialize and remove the active loader. |
| [AdaptivePerformanceProfilerStats](AdaptivePerformance.AdaptivePerformanceProfilerStats.md) | Profiler Stats reporting helper class. Stores all adaptive performance markers and helper functions. |
| [AdaptivePerformanceRenderSettings](AdaptivePerformance.AdaptivePerformanceRenderSettings.md) | This class is used to store changes to a number of rendering quality settings that are applied when using the Universal Render Pipeline. |
| [AdaptivePerformanceScaler](AdaptivePerformance.AdaptivePerformanceScaler.md) | Abstract class representing single feature that is controlled by AdaptivePerformanceIndexer. You control the quality through changing the levels, where 0 represents the controller not being applied and 1,2... as applied. As a result, a higher level represents lower visuals, but better performance. |
| [AdaptivePerformanceScalerProfile](AdaptivePerformance.AdaptivePerformanceScalerProfile.md) | Scaler profiles are used to combine all settings of scalers into one profile to be able to change the settings of each scaler at once. |
| [AdaptivePerformanceScalerSettings](AdaptivePerformance.AdaptivePerformanceScalerSettings.md) | Settings of indexer system. |
| [AdaptivePerformanceScalerSettingsBase](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase.md) | Settings of indexer system. |
| [AdaptivePerformanceSubsystem](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.md) | A class to define a provider subsystem for Adaptive Performance. |
| [AdaptivePerformanceSubsystemBase<T0,T1,T2>](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.md) | Base class for subsystems to create your custom provider subsystem to deliver data from your provider to Adaptive Performance. |
| [AdaptivePerformanceSubsystemDescriptor](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemDescriptor.md) | The Adaptive Performance Subsystem Descriptor is used for describing the subsystem so it can be picked up by the subsystem management system. |
| [AdaptivePhysics](AdaptivePerformance.AdaptivePhysics.md) | A scaler used by AdaptivePerformanceIndexer for adjusting how physics is applied. |
| [AdaptiveResolution](AdaptivePerformance.AdaptiveResolution.md) | A scaler used by AdaptivePerformanceIndexer to adjust the resolution of all render targets that allow dynamic resolution. If a device or graphics API doesn't support a dynamic resolution, it will use the rendering pipeline's render scale multiplier as a fallback. |
| [AdaptiveShadowCascade](AdaptivePerformance.AdaptiveShadowCascade.md) | A scaler used by AdaptivePerformanceIndexer to adjust the number of shadow cascades to be used. |
| [AdaptiveShadowDistance](AdaptivePerformance.AdaptiveShadowDistance.md) | A scaler used by AdaptivePerformanceIndexer to change the distance at which shadows are rendered. |
| [AdaptiveShadowmapResolution](AdaptivePerformance.AdaptiveShadowmapResolution.md) | A scaler used by AdaptivePerformanceIndexer to adjust the resolution of shadow maps. |
| [AdaptiveShadowQuality](AdaptivePerformance.AdaptiveShadowQuality.md) | A scaler used by AdaptivePerformanceIndexer to adjust the quality of shadows. |
| [AdaptiveSorting](AdaptivePerformance.AdaptiveSorting.md) | A scaler used by AdaptivePerformanceIndexer to change if objects in the scene are sorted by depth before rendering to reduce overdraw. |
| [AdaptiveTransparency](AdaptivePerformance.AdaptiveTransparency.md) | A scaler used by AdaptivePerformanceIndexer to toggle rendering of transparent objects. |
| [AdaptiveViewDistance](AdaptivePerformance.AdaptiveViewDistance.md) | A scaler used by AdaptivePerformanceIndexer for adjusting what view distance is applied to the camera. |
| [BasicProviderConstants](AdaptivePerformance.Basic.BasicProviderConstants.md) | Static class that stores the setting key for basic provider. |
| [BasicProviderSettings](AdaptivePerformance.Basic.BasicProviderSettings.md) | Basic provider Settings. |
| [Constants](AdaptivePerformance.Constants.md) | Constants used by Adaptive Performance. |
| [Holder](AdaptivePerformance.Holder.md) | Global access to the default Adaptive Performance interface and lifecycle management controls. |
| [IAdaptivePerformanceSettings](AdaptivePerformance.IAdaptivePerformanceSettings.md) | Provider Settings Interface as base class of the provider. Used to control the Editor runtime asset instance which stores the Settings. |

### Structs

| Struct | Description |
| --- | --- |
| [ClusterInfo](AdaptivePerformance.ClusterInfo.md) | The cluster info describes the CPU Cluster setup. |
| [FrameTiming](AdaptivePerformance.FrameTiming.md) | FrameTiming stores timing information about CPU, GPU, and the overall frame time. |
| [PerformanceBoostChangeEventArgs](AdaptivePerformance.PerformanceBoostChangeEventArgs.md) | Event arguments for boost changes. These are used in the PerformanceBottleneckChangeHandler. |
| [PerformanceBottleneckChangeEventArgs](AdaptivePerformance.PerformanceBottleneckChangeEventArgs.md) | Event arguments for performance bottleneck changes. These are used in the PerformanceBottleneckChangeHandler. |
| [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md) | The performance data record stores all information about the thermal and performance status and delivers it from the provider subsystem to Adaptive Performance for further processing. |
| [PerformanceLevelChangeEventArgs](AdaptivePerformance.PerformanceLevelChangeEventArgs.md) | Arguments for the performance level change event. These are used in the PerformanceLevelChangeHandler. |
| [PerformanceMetrics](AdaptivePerformance.PerformanceMetrics.md) | PerformanceMetrics store the current bottleneck, CPU, and GPU levels |
| [ThermalMetrics](AdaptivePerformance.ThermalMetrics.md) | ThermalMetrics stores the thermal state as TemperatureLevel, TemperatureTrend, and WarningLevel. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [Feature](AdaptivePerformance.Provider.Feature.md) | Feature flags See PerformanceDataRecord.ChangeFlags and AdaptivePerformanceSubsystem.Capabilities. |
| [LifecycleChangeType](AdaptivePerformance.LifecycleChangeType.md) | Types of Adaptive Performance lifecycle changes. |
| [PerformanceBottleneck](AdaptivePerformance.PerformanceBottleneck.md) | The performance bottleneck enum describes what is currently limiting the system. |
| [PerformanceControlMode](AdaptivePerformance.PerformanceControlMode.md) | Enum used to describe the performance control mode used by Adaptive Performance. Can be read from IDevicePerformanceControl.PerformanceControlMode. |
| [PerformanceMode](AdaptivePerformance.PerformanceMode.md) | The performance mode enum describes what is currently the active performance mode of the stystem. |
| [ScalerTarget](AdaptivePerformance.ScalerTarget.md) | Bottleneck flags that the scaler targets. |
| [ScalerVisualImpact](AdaptivePerformance.ScalerVisualImpact.md) | Scaler impact on visuals. |
| [StateAction](AdaptivePerformance.StateAction.md) | Describes what action is needed to stabilize. |
| [WarningLevel](AdaptivePerformance.WarningLevel.md) | Warning levels are used in the ThermalMetrics and describe the thermal status of the device. There are three possible statuses. |
