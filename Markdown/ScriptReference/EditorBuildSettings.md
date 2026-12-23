---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorBuildSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorBuildSettings.html"
source_sha256: eec1538b52f454d4b145a43c3dfd02b00a8849a71fc73178c27025d2b7a30dd9
---

# EditorBuildSettings

class in
UnityEditor

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

This class allows you to modify the Editor [Build Settings](../Manual/BuildSettings.md) via script.

EditorBuildSettings is stored in `ProjectSettings/EditorBuildSettings.asset`. Typically this file should be included in source control.  
  
**Scene List**  
  
The `ProjectSettings/EditorBuildSettings.asset` file contains the global scene list, which defines scenes to be included in the Player build.
This list can be overridden by the active [BuildProfile](Build.Profile.BuildProfile.md). For more information see [Override settings with build profiles](../Manual/build-profiles-override-settings.md).  
  
**Config Objects**  
  
EditorBuildSettings can be used to persist references to configuration objects.  
  
In this context a config object is an asset, typically a [ScriptableObject](ScriptableObject.md), that contains configuration settings.
The objects listed in EditorBuildSettings are not automatically included in the build, making them ideal for editor-only settings.
These assets could be accessed by custom build scripts, build callbacks, or any other script running in the editor.  
  
API for working with config objects:

- [EditorBuildSettings.AddConfigObject](EditorBuildSettings.AddConfigObject.md)
- [EditorBuildSettings.RemoveConfigObject](EditorBuildSettings.RemoveConfigObject.md)
- [EditorBuildSettings.TryGetConfigObject](EditorBuildSettings.TryGetConfigObject.md)
- [EditorBuildSettings.GetConfigObjectNames](EditorBuildSettings.GetConfigObjectNames.md)

**Config Object Example**
  
  
Consider a package with a ScriptableObject-derived class for quality settings.
You can customize these settings and create multiple assets, with different values for various contexts.
Use [EditorBuildSettings.AddConfigObject](EditorBuildSettings.AddConfigObject.md) to track which asset should be considered as the "active" setting, marked by a distinctive name.
Then a build callback reads settings for the active quality settings by calling [EditorBuildSettings.TryGetConfigObject](EditorBuildSettings.TryGetConfigObject.md) with the designated name.  
  
Note: A similar feature is available for config objects that need to be included in the Player build, making them accessible to scripts running in the Player. See [PlayerSettings.SetPreloadedAssets](PlayerSettings.SetPreloadedAssets.md) and [PlayerSettings.GetPreloadedAssets](PlayerSettings.GetPreloadedAssets.md).  
  
Additional resources: [EditorBuildSettingsScene](EditorBuildSettingsScene.md), [EditorUserBuildSettings](EditorUserBuildSettings.md), [BuildPlayerOptions](BuildPlayerOptions.md), [SceneManager](SceneManagement.SceneManager.md), [IPreprocessBuildWithContext](Build.IPreprocessBuildWithContext.md).

### Static Properties

| Property | Description |
| --- | --- |
| [globalScenes](EditorBuildSettings-globalScenes.md) | The list of scenes used by all platform profiles and build profiles that do not override global scenes. |
| [scenes](EditorBuildSettings-scenes.md) | The list of scenes in the active platform profile or build profile to be included in the build. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddConfigObject](EditorBuildSettings.AddConfigObject.md) | Store a reference to a config object by name. |
| [GetConfigObjectNames](EditorBuildSettings.GetConfigObjectNames.md) | Return a string array containing the names of all stored config object references. |
| [RemoveConfigObject](EditorBuildSettings.RemoveConfigObject.md) | Remove a config object reference by name. |
| [TryGetConfigObject](EditorBuildSettings.TryGetConfigObject.md) | Retrieve a config object reference by name. |

### Events

| Event | Description |
| --- | --- |
| [sceneListChanged](EditorBuildSettings-sceneListChanged.md) | A delegate called whenever EditorBuildSettings.scenes is set. |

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

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
