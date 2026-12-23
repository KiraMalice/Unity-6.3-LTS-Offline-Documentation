---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.html"
source_sha256: 8413be721a2bd343eb3ce33e9b94bd4dc0cbc714638354378a84c4a90f0347e1
---

# BuildProfile

class in
UnityEditor.Build.Profile

/

Inherits from:[ScriptableObject](ScriptableObject.md)

## Declaration

```csharp

```

### Description

Provides a set of configuration settings you can use to build your application on a particular platform.

Additional resources: [BuildPlayerWithProfileOptions](BuildPlayerWithProfileOptions.md).

### Properties

| Property | Description |
| --- | --- |
| [overrideGlobalScenes](Build.Profile.BuildProfile-overrideGlobalScenes.md) | Overrides the global scene list. |
| [scenes](Build.Profile.BuildProfile-scenes.md) | The list of scenes specified in the build profile. |
| [scriptingDefines](Build.Profile.BuildProfile-scriptingDefines.md) | Lists the user-specified script compilation defines in the build profile. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddComponent](Build.Profile.BuildProfile.AddComponent.md) | Adds a ScriptableObject to the build profile as a sub-asset. Only one instance per type can be embedded within a build profile. |
| [CreateComponent](Build.Profile.BuildProfile.CreateComponent.md) | Creates a new instance of a given scriptable object and adds it as a sub-asset to the build profile. Only one instance per type can be embedded within a build profile. |
| [GetComponent](Build.Profile.BuildProfile.GetComponent.md) | Returns a component of type T. For PlayerSettings, returns the global fallback if no PlayerSettings component is found. Returns null if the component isn't available. |
| [GetScenesForBuild](Build.Profile.BuildProfile.GetScenesForBuild.md) | Obtains the list of scenes used when building with the build profile. |
| [RemoveComponent](Build.Profile.BuildProfile.RemoveComponent.md) | Removes a component of type T from a given build profile. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetActiveBuildProfile](Build.Profile.BuildProfile.GetActiveBuildProfile.md) | Gets the active build profile. |
| [GetActiveComponent](Build.Profile.BuildProfile.GetActiveComponent.md) | Returns a component of type T from the active build profile. For PlayerSettings, returns the global fallback if no PlayerSettings component is found. Returns null if the component isn't available. |
| [SetActiveBuildProfile](Build.Profile.BuildProfile.SetActiveBuildProfile.md) | Sets the active build profile. |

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
