---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.BuildUsageTagSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.BuildUsageTagSet.html"
source_sha256: 5f03eaa351db6ad3b7fc24e7da59dd0e0982e521f4be83037adeecbfa643a88d
---

# BuildUsageTagSet

class in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Container for holding information about how objects are being used in a build.

This class helps ensure the correct Shared Variants, Mesh Channels, and more are included in the build correctly.  
  
Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Constructors

| Constructor | Description |
| --- | --- |
| [BuildUsageTagSet](Build.Content.BuildUsageTagSet-ctor.md) | Default constructor for an empty BuildUsageTagSet. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Build.Content.BuildUsageTagSet.Dispose.md) | Dispose the BuildUsageTagSet destroying all internal state. |
| [Equals](Build.Content.BuildUsageTagSet.Equals.md) | Returns true if the objects are equal. |
| [FilterToSubset](Build.Content.BuildUsageTagSet.FilterToSubset.md) | Filters this BuildUsageTagSet instance to remove references to any objects that are not in the array of ObjectIdentifiers specified by objectIds. |
| [GetHash128](Build.Content.BuildUsageTagSet.GetHash128.md) | Gets the hash for the BuildReferenceMap. |
| [GetHashCode](Build.Content.BuildUsageTagSet.GetHashCode.md) | Gets the hash code for the BuildUsageTagSet. |
| [GetObjectData](Build.Content.BuildUsageTagSet.GetObjectData.md) | ISerializable method for serialization support outside of Unity's internal serialization system. |
| [GetObjectIdentifiers](Build.Content.BuildUsageTagSet.GetObjectIdentifiers.md) | Returns an array of ObjectIdentifiers that this BuildUsageTagSet contains usage information about. |
| [UnionWith](Build.Content.BuildUsageTagSet.UnionWith.md) | Adds the Object usage information from another BuildUsageTagSet to this BuildUsageTagSet. |
