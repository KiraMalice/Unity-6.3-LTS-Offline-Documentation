---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.RevertIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.RevertIsValid.html"
source_sha256: 5f0e907927b8bfd2864ee092a925e8cfbebed7a83433a53bc77a0d94e6f4f86f
---

# [Provider](VersionControl.Provider.md).RevertIsValid

## Declaration

```csharp
public static bool RevertIsValid(VersionControl.AssetList assets,
VersionControl.RevertMode mode);
```

## Declaration

```csharp
public static bool RevertIsValid(VersionControl.Asset asset,
VersionControl.RevertMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets to test. |
| asset | Asset to test. |
| mode | Revert mode to test for. |

### Description

Returns true if [Provider.Revert](VersionControl.Provider.Revert.md) is a valid task to perform on at least one of the given assets in the list.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/RevertIsValid")]
    public static void ExampleRevertIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Debug.Log(Provider.RevertIsValid(assets, RevertMode.Normal));
    }
}
```

Do note that, [RevertMode.Unchanged](VersionControl.RevertMode.Unchanged.md) will only test locally checked out and locked files. While the [RevertMode.Normal](VersionControl.RevertMode.Normal.md) will test locally checked out, locked, added and deleted files.
