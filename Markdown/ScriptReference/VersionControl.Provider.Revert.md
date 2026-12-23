---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Revert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Revert.html"
source_sha256: df7fcc437d47f982df9f44af90bb95894c25ca177f1f4a83ec672492b8656894
---

# [Provider](VersionControl.Provider.md).Revert

## Declaration

```csharp
public static VersionControl.Task Revert(VersionControl.AssetList assets,
VersionControl.RevertMode mode);
```

## Declaration

```csharp
public static VersionControl.Task Revert(VersionControl.Asset asset,
VersionControl.RevertMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | The list of assets to be reverted. |
| asset | The asset to be reverted. |
| mode | How to revert the assets. |

### Description

Reverts the specified assets by undoing any changes done since the last time you synced.

The last sync time is usually when [Provider.GetLatest](VersionControl.Provider.GetLatest.md) was last issued but may differ if an external version control client is used at the same time.  
  
Note that after this operation is completed, Asset Database is not refreshed automatically. It can be updated by calling [AssetDatabase.Refresh](AssetDatabase.Refresh.md).

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Revert")]
    public static void ExampleRevert()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Task t = Provider.Revert(assets, RevertMode.Normal);
        t.Wait();
    }
}
```

[Provider.Revert](VersionControl.Provider.Revert.md) can be used with two different revert modes - normal and unchanged. The normal revert mode reverts all of the local changes made while the unchanged mode only reverts files that haven't been modified yet.
