---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.AddIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.AddIsValid.html"
source_sha256: 1be2cb38761a68ccc3dc0afdc289f77a6da50bcf4aeac24dc555946518b5c10d
---

# [Provider](VersionControl.Provider.md).AddIsValid

## Declaration

```csharp
public static bool AddIsValid(VersionControl.AssetList assets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets to test. |

### Description

Given a list of assets this function returns true if [Provider.Add](VersionControl.Provider.Add.md) is a valid task to perform on at least one of the assets in the list.

An Asset is considered to be valid for adding if it has not already been added to the version control provider. If it has already been added, it is invalid for adding.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/AddIsValid")]
    static void ExampleAddIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.mat"));
        Debug.Log(Provider.AddIsValid(assets));
    }
}
```
