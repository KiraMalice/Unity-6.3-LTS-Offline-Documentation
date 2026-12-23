---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LocalizationAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LocalizationAsset.html"
source_sha256: 4f63af4ab3e68182cf6e55682ce5cd3076f72199c029ea0324461c6eb65ff97f
---

# LocalizationAsset

class in
UnityEngine

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

An asset to represent a table of localized strings for one specific locale.

### Properties

| Property | Description |
| --- | --- |
| [isEditorAsset](LocalizationAsset-isEditorAsset.md) | Is this asset used to localize UI components of the Unity Editor |
| [localeIsoCode](LocalizationAsset-localeIsoCode.md) | ISO Code used to identify the locale. ex: en-uk, zh-hans, ja |

### Constructors

| Constructor | Description |
| --- | --- |
| [LocalizationAsset](LocalizationAsset-ctor.md) | Creates a new empty LocalizationAsset object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetLocalizedString](LocalizationAsset.GetLocalizedString.md) | Get the localized string for the specified key. |
| [SetLocalizedString](LocalizationAsset.SetLocalizedString.md) | Set the localized string for the specified key |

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
