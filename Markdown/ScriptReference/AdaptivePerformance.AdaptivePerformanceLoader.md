---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceLoader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceLoader.html"
source_sha256: 4f7ae43b1b8218a7ceba26c294dd1f8c3a2d913e9bc3c032222c4f793b84cd27
---

# AdaptivePerformanceLoader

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

Adaptive Performance Loader abstract class used as a base class for specific provider implementations. Providers should implement
subclasses of this to provide specific initialization and management implementations that make sense for their supported
scenarios and needs.

### Properties

| Property | Description |
| --- | --- |
| [Initialized](AdaptivePerformance.AdaptivePerformanceLoader.Initialized.md) | Returns if the provider loader was initialized successfully. |
| [Running](AdaptivePerformance.AdaptivePerformanceLoader.Running.md) | Returns if the provider loader is currently running. |

### Public Methods

| Method | Description |
| --- | --- |
| [Deinitialize](AdaptivePerformance.AdaptivePerformanceLoader.Deinitialize.md) | Ask loader to deinitialize all initialized subsystems. |
| [GetDefaultSubsystem](AdaptivePerformance.AdaptivePerformanceLoader.GetDefaultSubsystem.md) | Gets the loaded default subsystem. |
| [GetLoadedSubsystem](AdaptivePerformance.AdaptivePerformanceLoader.GetLoadedSubsystem.md) | Gets the loaded subsystem of the specified type. This is implementation-specific, because implementations contain data on what they have loaded and how best to get it. |
| [GetSettings](AdaptivePerformance.AdaptivePerformanceLoader.GetSettings.md) | Gets the Settings of the loader used to descibe the loader and subsystems. |
| [Initialize](AdaptivePerformance.AdaptivePerformanceLoader.Initialize.md) | Initialize the loader. This should initialize all subsystems to support the desired runtime setup this loader represents. |
| [Start](AdaptivePerformance.AdaptivePerformanceLoader.Start.md) | Ask loader to start all initialized subsystems. |
| [Stop](AdaptivePerformance.AdaptivePerformanceLoader.Stop.md) | Ask loader to stop all initialized subsystems. |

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
