---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Callbacks.RunBeforePackageAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Callbacks.RunBeforePackageAttribute.html"
source_sha256: 1526fe5380c983bfb9037a5348444d8c55f1fa91ce6bce7467fc47e81ff82820
---

# RunBeforePackageAttribute

class in
UnityEditor.Callbacks

## Declaration

```csharp

```

### Description

Add this attribute to a callback method to mark that this callback must be run before any callbacks that are part of the specified package.

To define dependencies for a callback, use the following attributes:

- [RunAfterClassAttribute](Callbacks.RunAfterClassAttribute.md), [RunBeforeClassAttribute](Callbacks.RunBeforeClassAttribute.md)
- [RunAfterAssemblyAttribute](Callbacks.RunAfterAssemblyAttribute.md), [RunBeforeAssemblyAttribute](Callbacks.RunBeforeAssemblyAttribute.md)
- [RunAfterPackageAttribute](Callbacks.RunAfterPackageAttribute.md), [RunBeforePackageAttribute](Callbacks.RunBeforePackageAttribute.md)

When the callback is invoked, Unity generates a dependency graph and uses topological sorting to ensure that all dependencies are run in sequence based on their dependencies. If callbacks dependencies are not present in the project then the instruction will be ignored during the generation of the dependency graph.  
  
**Note:** Defining callback dependencies is currently only supported by the [AssetPostprocessor.OnPostprocessAllAssets](AssetPostprocessor.OnPostprocessAllAssets.md) callback.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;

// This will be run between the Addressables and Localization packages.
class Example : AssetPostprocessor
{
    [RunAfterPackage("com.unity.addressables")]
    [RunBeforePackage("com.unity.localization")]
    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)
    {
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [packageName](Callbacks.RunBeforePackageAttribute-packageName.md) | The name of the package that should be run after this callback. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RunBeforePackageAttribute](Callbacks.RunBeforePackageAttribute-ctor.md) | Add this attribute to a callback method to mark that this callback must be run before any callbacks that are part of the specified package. |
