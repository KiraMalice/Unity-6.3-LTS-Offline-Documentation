---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Callbacks.RunBeforeAssemblyAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Callbacks.RunBeforeAssemblyAttribute-ctor.html"
source_sha256: 14c63b1596468af9dac59dbc0594a5ffc3ba52b98d863734ee66123ddb3586b6
---

# RunBeforeAssemblyAttribute Constructor

## Declaration

```csharp
public RunBeforeAssemblyAttribute(string assemblyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assemblyName | The name of the assembly that should be called after this callback. |

### Description

Add this attribute to a callback method to indicate that this callback must be run before any callbacks that are part of the specified assembly.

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

// This example shows how to ensure that a callback is called before the Addressables assembly has been called.
class MyPostprocessor : AssetPostprocessor
{
    [RunBeforeAssembly("Unity.Addressables.Editor")]
    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)
    {
        Debug.Log("MyAllPostprocessor");
    }
}
```
