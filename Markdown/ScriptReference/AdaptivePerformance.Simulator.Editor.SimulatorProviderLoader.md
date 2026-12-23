---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.html"
source_sha256: 1829937bcc262331f0c8679e211e303e049b99da8bcfd25f3d7568b0e7ae7306
---

# SimulatorProviderLoader

class in
UnityEditor.AdaptivePerformance.Simulator.Editor

/

Inherits from:[AdaptivePerformance.AdaptivePerformanceLoaderHelper](AdaptivePerformance.AdaptivePerformanceLoaderHelper.md)

## Declaration

```csharp

```

### Description

SimulatorProviderLoader implements the loader for the Adaptive Performance Device Simulator plugin.

### Properties

| Property | Description |
| --- | --- |
| [Initialized](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.Initialized.md) | Returns if the provider loader was initialized successfully. |
| [Running](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.Running.md) | Returns if the provider loader is currently running. |
| [simulatorSubsystem](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader-simulatorSubsystem.md) | Returns the currently active Simulator Subsystem instance, if any. |

### Public Methods

| Method | Description |
| --- | --- |
| [Deinitialize](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.Deinitialize.md) | Implementation of AdaptivePerformanceLoader.Deinitialize. |
| [GetDefaultSubsystem](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.GetDefaultSubsystem.md) | Implementation of AdaptivePerformanceLoader.GetDefaultSubsystem |
| [GetSettings](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.GetSettings.md) | Implementation of AdaptivePerformanceLoader.GetSettings. |
| [Initialize](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.Initialize.md) | Implementation of AdaptivePerformanceLoader.Initialize. |
| [Start](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.Start.md) | Implementation of AdaptivePerformanceLoader.Start. |
| [Stop](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.Stop.md) | Implementation of AdaptivePerformanceLoader.Stop. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Initialized](AdaptivePerformance.AdaptivePerformanceLoader.Initialized.md) | Returns if the provider loader was initialized successfully. |
| [Running](AdaptivePerformance.AdaptivePerformanceLoader.Running.md) | Returns if the provider loader is currently running. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetLoadedSubsystem](AdaptivePerformance.AdaptivePerformanceLoader.GetLoadedSubsystem.md) | Gets the loaded subsystem of the specified type. This is implementation-specific, because implementations contain data on what they have loaded and how best to get it. |
| [GetLoadedSubsystem](AdaptivePerformance.AdaptivePerformanceLoaderHelper.GetLoadedSubsystem.md) | Gets the loaded subsystem of the specified type. This is implementation-specific, because implementations contain data on what they have loaded and how best to get it. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CreateSubsystem](AdaptivePerformance.AdaptivePerformanceLoaderHelper.CreateSubsystem.md) | Creates a subsystem with a given list of descriptors and a specific subsystem id. |
| [DestroySubsystem](AdaptivePerformance.AdaptivePerformanceLoaderHelper.DestroySubsystem.md) | Destroy a subsystem instance of a given type. Subsystem is assumed to already be loaded from a previous call to CreateSubsystem. |
| [StartSubsystem](AdaptivePerformance.AdaptivePerformanceLoaderHelper.StartSubsystem.md) | Start a subsystem instance of a given type. Subsystem is assumed to already be loaded from a previous call to CreateSubsystem. |
| [StopSubsystem](AdaptivePerformance.AdaptivePerformanceLoaderHelper.StopSubsystem.md) | Stop a subsystem instance of a given type. Subsystem is assumed to already be loaded from a previous call to CreateSubsystem. |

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
