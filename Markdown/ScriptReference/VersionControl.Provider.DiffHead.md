---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.DiffHead.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.DiffHead.html"
source_sha256: c0e5c8999edca6137b07da172a8bb4f6571d9f731e402efb3dbaaf207bb8bf2c
---

# [Provider](VersionControl.Provider.md).DiffHead

## Declaration

```csharp
public static VersionControl.Task DiffHead(VersionControl.AssetList assets,
bool includingMetaFiles);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets to diff. |
| includingMetaFiles | Whether or not to include the .meta file. |

### Description

Starts a task for showing a diff of the given assets versus their head revision.

Do note that some asset types do not save their changes to disk right after making them so it is recommended to manually save the asset using [AssetDatabase.SaveAssets](AssetDatabase.SaveAssets.md) before calling the diff tool.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Diff")]
    public static void ExampleDiff()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        AssetDatabase.SaveAssets();
        Provider.DiffHead(assets, includingMetaFiles: false);
    }
}
```
