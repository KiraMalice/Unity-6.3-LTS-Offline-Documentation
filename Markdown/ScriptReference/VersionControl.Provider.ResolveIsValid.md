---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.ResolveIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.ResolveIsValid.html"
source_sha256: d19d0e912d4f41906cedf877bfb2642a1cc8392a1975acacc7d46b8a91bf5eb2
---

# [Provider](VersionControl.Provider.md).ResolveIsValid

## Declaration

```csharp
public static bool ResolveIsValid(VersionControl.AssetList assets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | The list of asset to be resolved. |

### Description

Tests if any of the assets in the list have the conflicted state and can be resolved.

Returns true if one or more assets in the list are resolvable.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/ResolveIsValid")]
    public static void ExampleResolveIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        bool valid = Provider.ResolveIsValid(assets);
        Debug.Log("Can the file be resolved?" + valid);
    }
}
```
