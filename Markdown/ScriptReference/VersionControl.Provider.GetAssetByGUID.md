---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.GetAssetByGUID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.GetAssetByGUID.html"
source_sha256: 761c660b5bff11790ebc6ac92e36c1deccf27df22ae4a7780f48bce5b6180e6b
---

# [Provider](VersionControl.Provider.md).GetAssetByGUID

## Declaration

```csharp
public static VersionControl.Asset GetAssetByGUID(string guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | GUID of asset. |

### Description

Returns version control information about an asset from a given GUID.

Returns null if the GUID is not known by the Unity Editor.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/GetAssetByGUID")]
    static void ExampleGetAssetByGUID()
    {
        string guid = AssetDatabase.AssetPathToGUID("Assets/ExampleAsset.mat");
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByGUID(guid));
        Debug.Log("Found an asset:  " + assets[0].name.ToString());
    }
}
```
