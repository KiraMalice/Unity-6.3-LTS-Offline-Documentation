---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlObject.html"
source_sha256: 681104986358e9e4b95d96784d87f1bc3c21f9bc99a27edfe79c3711cfeb3056
---

# VersionControlObject

class in
UnityEditor.VersionControl

/

Inherits from:[ScriptableObject](ScriptableObject.md)

## Declaration

```csharp

```

### Description

The abstract base class for representing a version control system.

You can add support for a custom VCS by creating a new class derived from VersionControlObject and applying the [VersionControlAttribute](VersionControl.VersionControlAttribute.md).

```csharp
using UnityEditor.VersionControl;
using UnityEngine;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject
{
    public override void OnActivate()
    {
        Debug.Log("Custom VCS activated.");
    }

    public override void OnDeactivate()
    {
        Debug.Log("Custom VCS deactivated.");
    }
}
```

Using the example above, a new VCS option called *Custom* will show up in Version Control settings window. You should only perform VCS operations when a VersionControlObject is activated. [OnActivate](VersionControl.VersionControlObject.OnActivate.md) and [OnDeactivate](VersionControl.VersionControlObject.OnDeactivate.md) methods are called on your class to notify your code about the change.  
  
Any persistent settings that must survive between Unity sessions (for example, the username or password) must be handled either by the underlying VCS, by using [EditorUserSettings](EditorUserSettings.md), or stored in a file. This is because the VersionControlObject is not serialized to disk and a new instance is created every time Unity starts up or when the VCS is activated.  
  
The VersionControlObject is derived from [ScriptableObject](ScriptableObject.md). This makes [domain reloading](../Manual/domain-reloading.md) handling simpler. You can add [ScriptableObject.OnEnable](ScriptableObject.OnEnable.md) method to restore the state if needed.  
  
You can use [AssetModificationProcessor](AssetModificationProcessor.md) and [AssetPostprocessor.OnPostprocessAllAssets](AssetPostprocessor.OnPostprocessAllAssets.md) to get notifications from Unity when it wants to edit, add or remove assets.  
  
Additional resources: [VersionControlAttribute](VersionControl.VersionControlAttribute.md), [VersionControlManager](VersionControl.VersionControlManager.md), [EditorUserSettings](EditorUserSettings.md), [ScriptableObject](ScriptableObject.md), [AssetModificationProcessor](AssetModificationProcessor.md), [AssetPostprocessor](AssetPostprocessor.md).

### Properties

| Property | Description |
| --- | --- |
| [isConnected](VersionControl.VersionControlObject-isConnected.md) | Tests whether the VersionControlObject is connected to an underlying version control system. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetExtension](VersionControl.VersionControlObject.GetExtension.md) | Gets optional extension object. |
| [OnActivate](VersionControl.VersionControlObject.OnActivate.md) | Called when your version control system is activated. |
| [OnDeactivate](VersionControl.VersionControlObject.OnDeactivate.md) | Called when your version control system is deactivated. |
| [Refresh](VersionControl.VersionControlObject.Refresh.md) | Called when the cached state should be discarded and the new state should be retrieved from the underlying VCS. |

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
