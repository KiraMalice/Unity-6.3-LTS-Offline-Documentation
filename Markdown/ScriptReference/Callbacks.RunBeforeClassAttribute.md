---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Callbacks.RunBeforeClassAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Callbacks.RunBeforeClassAttribute.html"
source_sha256: 23e082d4e067e139d98b0a98e14bb5b12437b08381e03a82bb6db494e3cb94bf
---

# RunBeforeClassAttribute

class in
UnityEditor.Callbacks

## Declaration

```csharp

```

### Description

Add this attribute to a callback method to mark that this callback must be run before any callbacks that are part of the specified class.

To define dependencies for a callback, use the following attributes:

- [RunAfterClassAttribute](Callbacks.RunAfterClassAttribute.md), [RunBeforeClassAttribute](Callbacks.RunBeforeClassAttribute.md)
- [RunAfterAssemblyAttribute](Callbacks.RunAfterAssemblyAttribute.md), [RunBeforeAssemblyAttribute](Callbacks.RunBeforeAssemblyAttribute.md)
- [RunAfterPackageAttribute](Callbacks.RunAfterPackageAttribute.md), [RunBeforePackageAttribute](Callbacks.RunBeforePackageAttribute.md)

When the callback is invoked, Unity generates a dependency graph and uses topological sorting to ensure that all dependencies are run in sequence based on their dependencies. If callbacks dependencies are not present in the project then the instruction will be ignored during the generation of the dependency graph.  
  
**Note:** Defining callback dependencies is currently only supported by the [AssetPostprocessor.OnPostprocessAllAssets](AssetPostprocessor.OnPostprocessAllAssets.md) callback.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;

class RunFirst : AssetPostprocessor
{
    [RunBeforeClass(typeof(RunNext))]
    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)
    {
    }
}

class RunNext : AssetPostprocessor
{
    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)
    {
    }
}

class RunLast : AssetPostprocessor
{
    [RunAfterClass(typeof(RunNext))]
    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)
    {
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [classType](Callbacks.RunBeforeClassAttribute-classType.md) | The class type that should be run before this callback. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RunBeforeClassAttribute](Callbacks.RunBeforeClassAttribute-ctor.md) | Add this attribute to a callback method to mark that this callback must be run before any callbacks that are part of the specified class. |
