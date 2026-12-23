---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.BuildReferenceMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.BuildReferenceMap.html"
source_sha256: 23f6ffaeb3c032ccb0f195677572b3adf6bbd80ef8ff1d9bc1476c11f82a5a36
---

# BuildReferenceMap

class in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Container for holding information about where objects will be serialized in a build.

This class helps ensure that Object references can be correctly resolved in the final built data.  
  
Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Constructors

| Constructor | Description |
| --- | --- |
| [BuildReferenceMap](Build.Content.BuildReferenceMap-ctor.md) | Default constructor for an empty BuildReferenceMap. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddMapping](Build.Content.BuildReferenceMap.AddMapping.md) | Adds a mapping for a single Object to where it will be serialized out to the build. |
| [AddMappings](Build.Content.BuildReferenceMap.AddMappings.md) | Adds mappings for a set of Objects to where they will be serialized out to the build. |
| [Dispose](Build.Content.BuildReferenceMap.Dispose.md) | Dispose the BuildReferenceMap destroying all internal state. |
| [Equals](Build.Content.BuildReferenceMap.Equals.md) | Returns true if the objects are equal. |
| [FilterToSubset](Build.Content.BuildReferenceMap.FilterToSubset.md) | Filters this BuildReferenceMap instance to remove references to any objects that are not in the array of ObjectIdentifiers specified by objectIds. |
| [GetHash128](Build.Content.BuildReferenceMap.GetHash128.md) | Gets the hash for the BuildReferenceMap. |
| [GetHashCode](Build.Content.BuildReferenceMap.GetHashCode.md) | Gets the hash code for the BuildReferenceMap. |
| [GetObjectData](Build.Content.BuildReferenceMap.GetObjectData.md) | ISerializable method for serialization support outside of Unity's internal serialization system. |
