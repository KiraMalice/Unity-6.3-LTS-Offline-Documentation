---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Callbacks.RunBeforeClassAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Callbacks.RunBeforeClassAttribute-ctor.html"
source_sha256: 7721e4ceb3d20939e8b6aec7928dfb11230ea0b318be474c112b9b5debd0999a
---

# RunBeforeClassAttribute Constructor

## Declaration

```csharp
public RunBeforeClassAttribute(Type type);
```

## Declaration

```csharp
public RunBeforeClassAttribute(string assemblyQualifiedName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The class type that should be run after this callback. |
| assemblyQualifiedName | The assembly-qualified name of the class type that should be run after this callback. This dependency attribute will be ignored when the name can not be resolved, such as if the class is not present in the current project. |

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
