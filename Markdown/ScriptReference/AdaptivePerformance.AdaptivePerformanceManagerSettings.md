---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings.html"
source_sha256: b15abc5093c2fb110a79276c637dd74e5a21a79ee3b536b09c8c844d362b6be5
---

# AdaptivePerformanceManagerSettings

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

Class to handle active loader and subsystem management for Adaptive Performance. This class is to be added as a
ScriptableObject asset in your project and should only be referenced by an [AdaptivePerformanceGeneralSettings](AdaptivePerformance.AdaptivePerformanceGeneralSettings.md)
instance for its use.  
  
 Given a list of loaders, it will attempt to load each loader in the given order. Unity will use the first
loader that is successful and ignore all remaining loaders. The successful loader
is accessible through the activeLoader property on the manager.  
  
 Depending on configuration, the [AdaptivePerformanceGeneralSettings](AdaptivePerformance.AdaptivePerformanceGeneralSettings.md) instance will automatically manage the active loader
at the correct points in the application lifecycle. You can override certain points in the active loader lifecycle
and manually manage them by toggling the [AdaptivePerformanceManagerSettings.automaticLoading](AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticLoading.md) and [AdaptivePerformanceManagerSettings.automaticRunning](AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticRunning.md)
properties. Disabling [AdaptivePerformanceManagerSettings.automaticLoading](AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticLoading.md) implies that you are responsible for the full lifecycle
of the Adaptive Performance session normally handled by the [AdaptivePerformanceGeneralSettings](AdaptivePerformance.AdaptivePerformanceGeneralSettings.md) instance. Setting this to false also sets
[AdaptivePerformanceManagerSettings.automaticRunning](AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticRunning.md) to false.  
  
 Disabling [AdaptivePerformanceManagerSettings.automaticRunning](AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticRunning.md) only implies that you are responsible for starting and stopping
the activeLoader through the StartSubsystems and StopSubsystems APIs.  
  
 Unity executes atomatic lifecycle management as follows:  
  
 " OnEnable calls InitializeLoader internally. The loader list will be iterated over and the first successful loader will be set as the active loader.
" Start calls StartSubsystems internally. Ask the active loader to start all subsystems.
" OnDisable calls StopSubsystems internally. Ask the active loader to stop all subsystems.
" OnDestroy calls DeinitializeLoader internally. Deinitialize and remove the active loader.

### Properties

| Property | Description |
| --- | --- |
| [activeLoader](AdaptivePerformance.AdaptivePerformanceManagerSettings-activeLoader.md) | Returns the current singleton active loader instance. |
| [automaticLoading](AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticLoading.md) | Get and set Automatic Loading state for this manager. When this is true, the manager will automatically call InitializeLoader and DeinitializeLoader for you. When false, automaticRunning is also set to false and remains that way. This means that disabling automatic loading disables all automatic behavior for the manager. |
| [automaticRunning](AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticRunning.md) | Get and set the automatic running state for this manager. When this is true, the manager will call StartSubsystems and StopSubsystems APIs at appropriate times. When false, or when automaticLoading is false, it is up to the user of the manager to handle that same functionality. |
| [isInitializationComplete](AdaptivePerformance.AdaptivePerformanceManagerSettings-isInitializationComplete.md) | Read-only boolean that is true if initialization is completed and false otherwise. Because initialization is handled as a Coroutine, applications that use the auto-lifecycle management of AdaptivePerformanceManager will need to wait for init to complete before checking for an ActiveLoader and calling StartSubsystems. |
| [loaders](AdaptivePerformance.AdaptivePerformanceManagerSettings-loaders.md) | List of loaders currently managed by this Adaptive Performance Manager instance. |

### Public Methods

| Method | Description |
| --- | --- |
| [ActiveLoaderAs](AdaptivePerformance.AdaptivePerformanceManagerSettings.ActiveLoaderAs.md) | Returns the current active loader, cast to the requested type. Useful shortcut when you need to get the active loader as something less generic than AdaptivePerformanceLoader. |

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
