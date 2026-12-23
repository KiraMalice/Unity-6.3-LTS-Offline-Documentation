---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Merge.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Merge.html"
source_sha256: efdcc9fbc8766b29b8d891275f18a913e3e3ac8fbe258375ef20faed58a63457
---

# [Provider](VersionControl.Provider.md).Merge

## Declaration

```csharp
public static VersionControl.Task Merge(VersionControl.AssetList assets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | The list of conflicting assets to be merged. |

### Description

Initiates a merge task to handle the merging of conflicting Assets. This invokes a merge tool, which you can set in the External Tools section of the Preferences window, on the conflicting Assets. When the merge task finishes, the [AssetList](VersionControl.AssetList.md) only contains the Assets that the tool could merge.

To correctly resolve the resulting [AssetList](VersionControl.AssetList.md) states (and replace the files with the correct, merged version), you must call a subsequent [Provider.Resolve](VersionControl.Provider.Resolve.md) task with a [ResolveMethod.UseMerged](VersionControl.ResolveMethod.UseMerged.md) ResolveMethod.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Merge")]
    public static void ExampleMerge()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Task t1 = Provider.Merge(assets);
        t1.Wait();
        Task t2 = Provider.Resolve(assets, ResolveMethod.UseMerged);
        t2.Wait();
    }
}
```
