---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.SubmitIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.SubmitIsValid.html"
source_sha256: a6c6013a9d87a4dbeefab521ae2700ffacbda47a13b126be2e2590377d360d15
---

# [Provider](VersionControl.Provider.md).SubmitIsValid

## Declaration

```csharp
public static bool SubmitIsValid(VersionControl.ChangeSet changeset,
VersionControl.AssetList assets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| changeset | The changeset to submit. |
| assets | The asset to submit. |

### Description

Returns true if submitting the assets is a valid operation.

Do note that the task will always return true if the changeset parameter is set to an existing changeset.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/SubmitIsValid")]
    public static void ExampleSubmitIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Debug.Log(Provider.SubmitIsValid(null, assets));
    }
}
```
