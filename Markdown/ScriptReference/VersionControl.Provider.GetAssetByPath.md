---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.GetAssetByPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.GetAssetByPath.html"
source_sha256: ca42d2c48d849e830b19b9582279374a00213d1bcbc149486d5ad8df3f1222c4
---

# [Provider](VersionControl.Provider.md).GetAssetByPath

## Declaration

```csharp
public static VersionControl.Asset GetAssetByPath(string unityPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityPath | Path to asset. |

### Description

Returns the version control information about an asset. Can be used with "[AssetList](VersionControl.AssetList.md).Add" to add assets to a list for further version control actions.

Will return null if the path is not known by the Unity Editor or if the asset is local only and hasn't been added to version control yet.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/GetAssetByPath")]
    public static void ExampleGetAssetByPath()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Debug.Log("Found an asset:  " + assets[0].name.ToString());
    }
}
```
