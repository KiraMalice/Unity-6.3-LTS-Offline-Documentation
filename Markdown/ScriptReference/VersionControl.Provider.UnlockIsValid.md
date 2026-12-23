---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.UnlockIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.UnlockIsValid.html"
source_sha256: dc700fc1c54c8a14daec2680e6f53048ea25363ac8554b53bdf593090dbbf4c0
---

# [Provider](VersionControl.Provider.md).UnlockIsValid

## Declaration

```csharp
public static bool UnlockIsValid(VersionControl.AssetList assets);
```

## Declaration

```csharp
public static bool UnlockIsValid(VersionControl.Asset asset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | The asset list to test. |
| asset | The asset to test. |

### Description

Returns true if unlocking the assets is a valid operation.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/UnlockIsValid")]
    public static void ExampleUnlockIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Debug.Log(Provider.UnlockIsValid(assets));
    }
}
```
