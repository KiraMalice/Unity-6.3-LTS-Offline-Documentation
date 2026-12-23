---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorProviderSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorProviderSettings.html"
source_sha256: 2823d43ddf4cf1433502cb911b2443b3aecf9b8c222b7235e401989a7bad6d6c
---

# SimulatorProviderSettings

class in
UnityEditor.AdaptivePerformance.Simulator.Editor

/

Inherits from:[AdaptivePerformance.IAdaptivePerformanceSettings](AdaptivePerformance.IAdaptivePerformanceSettings.md)

## Declaration

```csharp

```

### Description

Provider Settings for Simulator Provider which controls the editor runtime asset instance which stores the Settings.

### Static Methods

| Method | Description |
| --- | --- |
| [GetSettings](AdaptivePerformance.Simulator.Editor.SimulatorProviderSettings.GetSettings.md) | Returns Samsung Provider Settings which are used by Adaptive Performance to apply Provider Settings. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [ActiveScalerProfile](AdaptivePerformance.IAdaptivePerformanceSettings.ActiveScalerProfile.md) | The currently active scaler profile. Only one scaler profile is active at a time. |
| [automaticGameMode](AdaptivePerformance.IAdaptivePerformanceSettings-automaticGameMode.md) | Whether automated target frame rate based on device GameMode settings should be used. |
| [automaticPerformanceMode](AdaptivePerformance.IAdaptivePerformanceSettings-automaticPerformanceMode.md) | The initial value of IDevicePerformanceControl.AutomaticPerformanceControl. |
| [defaultScalerProfilerIndex](AdaptivePerformance.IAdaptivePerformanceSettings-defaultScalerProfilerIndex.md) | Default scaler profile index. |
| [enableBoostOnStartup](AdaptivePerformance.IAdaptivePerformanceSettings-enableBoostOnStartup.md) | Whether CPU and GPU boost mode should be enabled on application startup. |
| [indexerSettings](AdaptivePerformance.IAdaptivePerformanceSettings-indexerSettings.md) | Settings of indexer system. |
| [logging](AdaptivePerformance.IAdaptivePerformanceSettings-logging.md) | Control debug logging. This setting only affects development builds. All logging is disabled in release builds. This setting can also be controlled after startup using IDevelopmentSettings.Logging. Logging is disabled by default. |
| [ScalerProfiles](AdaptivePerformance.IAdaptivePerformanceSettings.ScalerProfiles.md) | List of created scaler profiles for this provider. |
| [scalerSettings](AdaptivePerformance.IAdaptivePerformanceSettings-scalerSettings.md) | Settings of scaler system. |
| [statsLoggingFrequencyInFrames](AdaptivePerformance.IAdaptivePerformanceSettings-statsLoggingFrequencyInFrames.md) | Adjust the frequency in frames at which the application logs frame statistics to the console. This is only relevant when logging is enabled. See IDevelopmentSettings.Logging. This setting can also be controlled after startup using IDevelopmentSettings.LoggingFrequencyInFrames. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddScalerProfileWithDefaultScalers](AdaptivePerformance.IAdaptivePerformanceSettings.AddScalerProfileWithDefaultScalers.md) | Add a new scaler profile with default scaler settings. |
| [DeleteScalerProfileAt](AdaptivePerformance.IAdaptivePerformanceSettings.DeleteScalerProfileAt.md) | Delete a scaler profile at the given index. |
| [GetAvailableScalerProfiles](AdaptivePerformance.IAdaptivePerformanceSettings.GetAvailableScalerProfiles.md) | Returns a list of all available scaler profiles. |
| [LoadScalerProfile](AdaptivePerformance.IAdaptivePerformanceSettings.LoadScalerProfile.md) | Load a scaler profile from the settings. Unity update the values of all scalers in the profile to new ones. This is a heavy operation using reflection and should not be used per frame and only in load operations as it causes hitching and possible screen artifacts depending on which scalers are used in a scene. |
| [OnEnable](AdaptivePerformance.IAdaptivePerformanceSettings.OnEnable.md) | When Unity enables the serialized object it upgrades old files to the new format in the editor and saves the assets. Empty during runtime. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
