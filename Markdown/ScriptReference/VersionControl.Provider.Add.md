---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Add.html"
source_sha256: 81f05da8fd9a7704ad1c84b33db98b201ec5472456bc5c7e36a6ecf7ada27c1c
---

# [Provider](VersionControl.Provider.md).Add

## Declaration

```csharp
public static VersionControl.Task Add(VersionControl.AssetList assets,
bool recursive);
```

## Declaration

```csharp
public static VersionControl.Task Add(VersionControl.Asset asset,
bool recursive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets to add to version control system. |
| asset | Single asset to add to version control system. |
| recursive | Set this to true if adding should be done recursively into subfolders. |

### Description

Allows you to add files to [version control](../Manual/Versioncontrolintegration.md) via script.

If you have selected a [version control integration](../Manual/Versioncontrolintegration.md) in Unity's project settings panel, the default setting is for new files to be automatically added to [version control](../Manual/Versioncontrolintegration.md). However, you can disable the "Automatic add" option to prevent this. This method is intended to be used to allow you to add files to [version control](../Manual/Versioncontrolintegration.md) manually via script, if you have disabled "Automatic add".

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Add")]
    static void ExampleAdd()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Task t = Provider.Add(assets, recursive: false);
        t.Wait();
    }
}
```
