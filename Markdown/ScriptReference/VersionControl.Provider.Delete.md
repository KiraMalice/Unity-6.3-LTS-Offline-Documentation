---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Delete.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Delete.html"
source_sha256: ef39d20d830d35beb005f92780085f96f402e117af4277464fa2ec3bb7b96d81
---

# [Provider](VersionControl.Provider.md).Delete

## Declaration

```csharp
public static VersionControl.Task Delete(string assetProjectPath);
```

## Declaration

```csharp
public static VersionControl.Task Delete(VersionControl.AssetList assets);
```

## Declaration

```csharp
public static VersionControl.Task Delete(VersionControl.Asset asset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetProjectPath | The path to the asset that is to be deleted. |
| assets | List of assets to delete. |
| asset | Asset to delete. |

### Description

Starts a task to delete an Asset or a list of Assets from the disk and from the version control system.

Once the task has completed the resultCode of the task will tell if the assets were successfully deleted.  
  
Note that after this operation is completed, Asset Database is not refreshed automatically. It can be updated by calling [AssetDatabase.Refresh](AssetDatabase.Refresh.md).

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Delete")]
    public static void ExampleDelete()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs.meta"));
        Task t = Provider.Delete(assets);
        t.Wait();
    }
}
```
