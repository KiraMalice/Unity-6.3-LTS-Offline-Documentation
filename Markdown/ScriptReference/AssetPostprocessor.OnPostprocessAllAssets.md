---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPostprocessAllAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPostprocessAllAssets.html"
source_sha256: 35cce367c09ab37b47eea444e13a725084598703956a78f6ec4c041429728104
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths, bool didDomainReload)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| importedAssets | Array of paths to imported assets. |
| deletedAssets | Array of paths to deleted assets. |
| movedAssets | Array of paths to moved assets. |
| movedFromAssetPaths | Array of original paths for moved assets. |
| didDomainReload | Boolean set to true if there has been a domain reload. |

### Description

This is called after importing of any number of assets is complete (when the Assets progress bar has reached the end).

This call may occur after a manual reimport, or when you move an asset or a folder of assets to a new location in the Project window. Every string array item contains a file path relative to the Assets folder, under the Project root. `importedAssets` contains paths of all assets used in the operation. Each consecutive index of `movedAssets` and `movedFromAssetPaths` refers to the same asset.  
  
If you perform a bulk operation on several individual assets instead of a folder containing those assets, this function will be called once per asset with each individual asset as the only item in the various arrays.  
  
OnPostProcessAllAssets is called when the asset database finishes importing assets. You can safely perform any asset database operations from within this callback, such as loading, importing, moving or deleting assets.  
  
OnPostProcessAllAssets should be used for initialization after a domain reload, if the initialization requires asset operations like loading of assets. `didDomainReload` parameter can be checked whether there has been a domain reload. All domain reloads will cause OnPostprocessAllAssets to be called.  
  
Note: If your code causes any new asset imports during this callback, OnPostProcessAllAssets will be called again once those new imports are complete.  
  
Note that this function must be declared as `static`, that is it will not be called correctly if it is declared as an instance function.  
  
The order specified by GetPostprocessOrder does not affect this function, instead the order can be controlled by defining dependencies using the following attributes:

- [RunAfterClassAttribute](Callbacks.RunAfterClassAttribute.md), [RunBeforeClassAttribute](Callbacks.RunBeforeClassAttribute.md)
- [RunAfterAssemblyAttribute](Callbacks.RunAfterAssemblyAttribute.md), [RunBeforeAssemblyAttribute](Callbacks.RunBeforeAssemblyAttribute.md)
- [RunAfterPackageAttribute](Callbacks.RunAfterPackageAttribute.md), [RunBeforePackageAttribute](Callbacks.RunBeforePackageAttribute.md)

Note: A version of this callback without the `didDomainReload` parameter is also available (**OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)**)

```csharp
using UnityEngine;
using UnityEditor;

class MyAllPostprocessor : AssetPostprocessor
{ 
    // Increment the version number, when the AssetPostProcessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths, bool didDomainReload)
    {
        foreach (string str in importedAssets)
        {
            Debug.Log("Reimported Asset: " + str);
        }
        foreach (string str in deletedAssets)
        {
            Debug.Log("Deleted Asset: " + str);
        }

        for (int i = 0; i < movedAssets.Length; i++)
        {
            Debug.Log("Moved Asset: " + movedAssets[i] + " from: " + movedFromAssetPaths[i]);
        }

        if (didDomainReload)
        {
            Debug.Log("Domain has been reloaded");
        }
    }
}
```
