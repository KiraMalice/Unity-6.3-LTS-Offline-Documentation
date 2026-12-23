---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceScaler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceScaler.html"
source_sha256: 625a6773452e78782ab42290087106f7da4507adffecc58ccfcb9ae7a1b5e3e3
---

# AdaptivePerformanceScaler

class in
UnityEngine.AdaptivePerformance

/

Inherits from:[ScriptableObject](ScriptableObject.md)

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

Abstract class representing single feature that is controlled by [AdaptivePerformanceIndexer](AdaptivePerformance.AdaptivePerformanceIndexer.md).
You control the quality through changing the levels, where 0 represents the controller not being applied and 1,2... as applied.
As a result, a higher level represents lower visuals, but better performance.

### Properties

| Property | Description |
| --- | --- |
| [CpuImpact](AdaptivePerformance.AdaptivePerformanceScaler.CpuImpact.md) | Scaler impact on CPU so far in milliseconds. |
| [CurrentLevel](AdaptivePerformance.AdaptivePerformanceScaler.CurrentLevel.md) | Returns the current level of scale. |
| [DefaultSetting](AdaptivePerformance.AdaptivePerformanceScaler.DefaultSetting.md) | Default settings for this scaler. |
| [Enabled](AdaptivePerformance.AdaptivePerformanceScaler.Enabled.md) | Returns true if this scaler is active, otherwise returns false. |
| [GpuImpact](AdaptivePerformance.AdaptivePerformanceScaler.GpuImpact.md) | Scaler impact on GPU so far in milliseconds. |
| [IsMaxLevel](AdaptivePerformance.AdaptivePerformanceScaler.IsMaxLevel.md) | Returns true if the scaler can no longer be applied, otherwise returns false. |
| [MaxBound](AdaptivePerformance.AdaptivePerformanceScaler.MaxBound.md) | Returns the maximum boundary of this scaler. |
| [MaxLevel](AdaptivePerformance.AdaptivePerformanceScaler.MaxLevel.md) | Returns the maximum level of this scaler. |
| [MinBound](AdaptivePerformance.AdaptivePerformanceScaler.MinBound.md) | Returns the minimum boundary of this scaler. |
| [Name](AdaptivePerformance.AdaptivePerformanceScaler.Name.md) | Returns a string with the name of the scaler. |
| [NotLeveled](AdaptivePerformance.AdaptivePerformanceScaler.NotLeveled.md) | Returns true if the scaler is not applied, otherwise returns false. |
| [OverrideLevel](AdaptivePerformance.AdaptivePerformanceScaler.OverrideLevel.md) | Allows you to manually override the scaler level. If the value is -1, AdaptivePerformanceIndexer will handle levels, otherwise scaler will be forced to the value you specify. |
| [Scale](AdaptivePerformance.AdaptivePerformanceScaler.Scale.md) | Returns a generic scale of this scaler in range [0,1] which is applied to the quality. |
| [Target](AdaptivePerformance.AdaptivePerformanceScaler.Target.md) | Returns the bottlenecks that this scaler targets. |
| [VisualImpact](AdaptivePerformance.AdaptivePerformanceScaler.VisualImpact.md) | Returns the visual impact of scaler when applied. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyDefaultSetting](AdaptivePerformance.AdaptivePerformanceScaler.ApplyDefaultSetting.md) | Any scaler with settings in IAdaptivePerformanceSettings needs to call this method and provide the scaler specific setting. Unity uses the setting arguments in the base-scaler as the default settings. This is also used by Scaler Profiles to apply their Settings. |
| [CalculateCost](AdaptivePerformance.AdaptivePerformanceScaler.CalculateCost.md) | Calculate the cost of applying this particular scaler. |

### Protected Methods

| Method | Description |
| --- | --- |
| [Awake](AdaptivePerformance.AdaptivePerformanceScaler.Awake.md) | Ensures settings are applied during startup. |
| [OnDisabled](AdaptivePerformance.AdaptivePerformanceScaler.OnDisabled.md) | Callback when scaler gets disabled and removed from indexer |
| [OnEnabled](AdaptivePerformance.AdaptivePerformanceScaler.OnEnabled.md) | Callback when scaler gets enabled and added to the indexer |
| [OnLevel](AdaptivePerformance.AdaptivePerformanceScaler.OnLevel.md) | Callback for any level change |
| [OnLevelDecrease](AdaptivePerformance.AdaptivePerformanceScaler.OnLevelDecrease.md) | Callback for when the performance level is decreased. |
| [OnLevelIncrease](AdaptivePerformance.AdaptivePerformanceScaler.OnLevelIncrease.md) | Callback for when the performance level is increased. |
| [ScaleChanged](AdaptivePerformance.AdaptivePerformanceScaler.ScaleChanged.md) | Checks if scale changed based on the current level and returns true if scale changed false otherwise. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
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
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
