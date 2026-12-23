---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Callbacks.RunAfterAssemblyAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Callbacks.RunAfterAssemblyAttribute.html"
source_sha256: fa85291c3118ed6084156dea45f47a216cbd4c600ccf2c521de7901419002410
---

# RunAfterAssemblyAttribute

class in
UnityEditor.Callbacks

## Declaration

```csharp

```

### Description

Add this attribute to a callback method to mark that this callback must be run after any callbacks that are part of the specified assembly.

To define dependencies for a callback, use the following attributes:

- [RunAfterClassAttribute](Callbacks.RunAfterClassAttribute.md), [RunBeforeClassAttribute](Callbacks.RunBeforeClassAttribute.md)
- [RunAfterAssemblyAttribute](Callbacks.RunAfterAssemblyAttribute.md), [RunBeforeAssemblyAttribute](Callbacks.RunBeforeAssemblyAttribute.md)
- [RunAfterPackageAttribute](Callbacks.RunAfterPackageAttribute.md), [RunBeforePackageAttribute](Callbacks.RunBeforePackageAttribute.md)

When the callback is invoked, Unity generates a dependency graph and uses topological sorting to ensure that all dependencies are run in sequence based on their dependencies. If callbacks dependencies are not present in the project then the instruction will be ignored during the generation of the dependency graph.  
  
**Note:** Defining callback dependencies is currently only supported by the [AssetPostprocessor.OnPostprocessAllAssets](AssetPostprocessor.OnPostprocessAllAssets.md) callback.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEngine;

// This example shows how to ensure that a callback is called after the Addressables assembly has been called.
class MyPostprocessor : AssetPostprocessor
{
    [RunAfterAssembly("Unity.Addressables.Editor")]
    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)
    {
        Debug.Log("MyPostprocessor");
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [assemblyName](Callbacks.RunAfterAssemblyAttribute-assemblyName.md) | The name of the assembly that should be run before this callback. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RunAfterAssemblyAttribute](Callbacks.RunAfterAssemblyAttribute-ctor.md) | Add this attribute to a callback method to mark that this callback must be run after any callbacks that are part of the specified assembly. |
