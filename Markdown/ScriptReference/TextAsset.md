---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextAsset.html"
source_sha256: f993dcacafd02839c575cd4999d04e98fe95dacb2e4fc7c1c5508445cf6d38b2
---

# TextAsset

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-TextAsset.md "Go to TextAsset Component in the Manual")

## Declaration

```csharp

```

### Description

Represents a raw text or binary file asset.

You can use raw text files in your project as assets and get their contents through
this class. For more information, see [text](TextAsset-text.md).  
  
You can access the file as a raw byte array to access data from binary files. For more
information on how to access data from binary files, see [bytes](TextAsset-bytes.md) and [GetData](TextAsset.GetData.md).  
  
For more information about importing text or binary files into your project as Text Assets,
see [Text Asset](../Manual/class-TextAsset.md).

### Properties

| Property | Description |
| --- | --- |
| [bytes](TextAsset-bytes.md) | The raw bytes of the text asset. (Read Only) |
| [dataSize](TextAsset-dataSize.md) | The size of the text asset data in bytes. (Read Only) |
| [text](TextAsset-text.md) | The text contents of the file as a string. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [TextAsset](TextAsset-ctor.md) | Creates a new TextAsset with specified text contents. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetData](TextAsset.GetData.md) | Gets raw text asset data. |
| [ToString](TextAsset.ToString.md) | Returns the contents of the TextAsset as a read-only string. |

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
