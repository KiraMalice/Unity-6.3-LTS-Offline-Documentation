---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ObjectIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ObjectIdentifier.html"
source_sha256: c122b9e0e6e62d4ee5d71224f83082c9e98971b881b484d40374c97513206c60
---

# ObjectIdentifier

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Struct that identifies a specific object project wide.

Note: this struct and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [filePath](Build.Content.ObjectIdentifier-filePath.md) | The file path on disk that contains this object. (Only used for objects not known by the AssetDatabase). |
| [fileType](Build.Content.ObjectIdentifier-fileType.md) | Type of file that contains this object. |
| [guid](Build.Content.ObjectIdentifier-guid.md) | The specific asset that contains this object. |
| [localIdentifierInFile](Build.Content.ObjectIdentifier-localIdentifierInFile.md) | The index of the object inside a serialized file. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](Build.Content.ObjectIdentifier.CompareTo.md) | Implements the IComparable interface. |
| [Equals](Build.Content.ObjectIdentifier.Equals.md) | Returns true if the objects are equal. |
| [GetHashCode](Build.Content.ObjectIdentifier.GetHashCode.md) | Gets the hash code for the ObjectIdentifier. |
| [ToString](Build.Content.ObjectIdentifier.ToString.md) | Returns a nicely formatted string for this ObjectIdentifier. |

### Static Methods

| Method | Description |
| --- | --- |
| [ToEntityId](Build.Content.ObjectIdentifier.ToEntityId.md) | Tries to return the EntityId that represents this ObjectIdentifier. |
| [ToObject](Build.Content.ObjectIdentifier.ToObject.md) | Tries to find, load, and return the Object that represents this ObjectIdentifier. |
| [TryGetObjectIdentifier](Build.Content.ObjectIdentifier.TryGetObjectIdentifier.md) | Tries to convert a persistent Object into an ObjectIdentifier. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Build.Content.ObjectIdentifier-operator_ne.md) | Returns true if the ObjectIdentifiers are different. |
| [operator <](Build.Content.ObjectIdentifier-operator_lt.md) | Returns true if the first ObjectIdentifier is less than the second ObjectIdentifier. |
| [operator ==](Build.Content.ObjectIdentifier-operator_eq.md) | Returns true if the ObjectIdentifiers are the same. |
| [operator >](Build.Content.ObjectIdentifier-operator_gt.md) | Returns true if the first ObjectIdentifier is greater than the second ObjectIdentifier. |
