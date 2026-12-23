---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoScript.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoScript.html"
source_sha256: d57eddb124546a33595d09dfc71b554b60712d9b965409af6418af274c18c86f
---

# MonoScript

class in
UnityEditor

/

Inherits from:[TextAsset](TextAsset.md)

## Declaration

```csharp

```

### Description

Representation of Script assets.

This class represents C# files stored in the project.

### Public Methods

| Method | Description |
| --- | --- |
| [GetClass](MonoScript.GetClass.md) | Returns the System.Type object of the class implemented by this script. |

### Static Methods

| Method | Description |
| --- | --- |
| [FromMonoBehaviour](MonoScript.FromMonoBehaviour.md) | Returns the MonoScript object containing specified MonoBehaviour. |
| [FromScriptableObject](MonoScript.FromScriptableObject.md) | Returns the MonoScript object containing specified ScriptableObject. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |
| [bytes](TextAsset-bytes.md) | The raw bytes of the text asset. (Read Only) |
| [dataSize](TextAsset-dataSize.md) | The size of the text asset data in bytes. (Read Only) |
| [text](TextAsset-text.md) | The text contents of the file as a string. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [GetData](TextAsset.GetData.md) | Gets raw text asset data. |
| [ToString](TextAsset.ToString.md) | Returns the contents of the TextAsset as a read-only string. |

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
