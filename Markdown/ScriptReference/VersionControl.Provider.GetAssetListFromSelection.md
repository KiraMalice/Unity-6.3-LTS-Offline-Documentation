---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.GetAssetListFromSelection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.GetAssetListFromSelection.html"
source_sha256: e48882f5bd44ff7b39bb3ccd94709f33004d539c07c28db699934df0945f2d84
---

# [Provider](VersionControl.Provider.md).GetAssetListFromSelection

## Declaration

```csharp
public static VersionControl.AssetList GetAssetListFromSelection();
```

### Description

Returns the version control information about the currently selected Assets.

This method effectively adds all of the currently selected Assets to a [AssetList](VersionControl.AssetList.md) which can be used for further processing.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/GetAssetListFromSelection")]
    public static void ExampleGetAssetListFromSelection()
    {
        AssetList assets = Provider.GetAssetListFromSelection();
        Debug.Log("Selected asset: " + assets[0].name.ToString());
    }
}
```

The code above adds the currently selected Asset to an [AssetList](VersionControl.AssetList.md) and outputs its name to the console.
