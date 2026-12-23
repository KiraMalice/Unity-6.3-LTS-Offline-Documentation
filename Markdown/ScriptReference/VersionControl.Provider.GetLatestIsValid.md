---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.GetLatestIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.GetLatestIsValid.html"
source_sha256: 715280f8b77ab8687243c1655ae2a49721ac969a4ead073b8822d9ea92e76bf2
---

# [Provider](VersionControl.Provider.md).GetLatestIsValid

## Declaration

```csharp
public static bool GetLatestIsValid(VersionControl.AssetList assets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets to test. |

### Description

The task tests the given asset list and returns true if [Provider.GetLatest](VersionControl.Provider.GetLatest.md) is valid operation for one or more assets.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/GetLatestIsValid")]
    public static void ExampleGetLatestIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs.meta"));
        Task t = Provider.GetLatest(assets);
        t.Wait();
    }
}
```
