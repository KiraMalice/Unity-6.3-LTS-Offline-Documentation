---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.DiffIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.DiffIsValid.html"
source_sha256: 4084393a8ca77ea7b37f463ba729ac67294cff016ae8f4596566725d90e128bc
---

# [Provider](VersionControl.Provider.md).DiffIsValid

## Declaration

```csharp
public static bool DiffIsValid(VersionControl.AssetList assets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets. |

### Description

Returns true if starting a Diff task is a valid operation for at least one asset in the given [AssetList](VersionControl.AssetList.md).

When all of the assets in the list are not added to version control the task will return false, otherwise the result will always be true.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/DiffIsValid")]
    public static void ExampleDiffIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Debug.Log(Provider.DiffIsValid(assets));
    }
}
```
