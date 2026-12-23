---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceGeneralSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceGeneralSettings.html"
source_sha256: 7b6a20941550e2a1a64506f90cba0fc210f4a89e106e5ccf32ec766a33dba6d6
---

# AdaptivePerformanceGeneralSettings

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

A `ScriptableObject` that contains global settings applicable to all Adaptive Performance providers.

### Static Properties

| Property | Description |
| --- | --- |
| [Instance](AdaptivePerformance.AdaptivePerformanceGeneralSettings.Instance.md) | The current settings instance. |
| [k\_SettingsKey](AdaptivePerformance.AdaptivePerformanceGeneralSettings-k_SettingsKey.md) | The key used to query to get the current loader settings. |

### Properties

| Property | Description |
| --- | --- |
| [AssignedSettings](AdaptivePerformance.AdaptivePerformanceGeneralSettings.AssignedSettings.md) | The current active manager used to manage the Adaptive Performance lifetime. |
| [InitManagerOnStart](AdaptivePerformance.AdaptivePerformanceGeneralSettings.InitManagerOnStart.md) | Used to set if the manager is activated and initialized on startup. |
| [IsProviderInitialized](AdaptivePerformance.AdaptivePerformanceGeneralSettings.IsProviderInitialized.md) | Indicates if provider loader has been initialized. |
| [IsProviderStarted](AdaptivePerformance.AdaptivePerformanceGeneralSettings.IsProviderStarted.md) | Indicates if provider loader and subsystem has been started. |
| [Manager](AdaptivePerformance.AdaptivePerformanceGeneralSettings.Manager.md) | The current active manager used to manage the Adaptive Performance lifetime. |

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
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
