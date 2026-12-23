---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.LockIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.LockIsValid.html"
source_sha256: b594b7e8195e675ced82e6b7e4a0c7daeaada6dba7347e6a8b1bb977565a5389
---

# [Provider](VersionControl.Provider.md).LockIsValid

## Declaration

```csharp
public static bool LockIsValid(VersionControl.AssetList assets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets to test. |

### Description

Returns true if the [Provider.Lock](VersionControl.Provider.Lock.md) task can be executed on one or more assets from the given asset list.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/LockIsValid")]
    public static void ExampleLockIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Debug.Log("LockIsvalid?  " + Provider.LockIsValid(assets));
    }
}
```
