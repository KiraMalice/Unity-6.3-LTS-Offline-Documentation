---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Submit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Submit.html"
source_sha256: d9b92a19de0ae8a8b8ae5258d089be494c86f2ec9b0f4378759dd56339f01056
---

# [Provider](VersionControl.Provider.md).Submit

## Declaration

```csharp
public static VersionControl.Task Submit(VersionControl.ChangeSet changeset,
VersionControl.AssetList list,
string description,
bool saveOnly);
```

### Parameters

| Parameter | Description |
| --- | --- |
| changeset | The changeset to submit. |
| list | The list of assets to submit. |
| description | The description of the changeset. |
| saveOnly | If true then only save the changeset to be submitted later. |

### Description

Starts a task that submits the assets to version control.

In version control systems like Git new changes have to be committed and then pushed to the repository separately. In Perforce or Plastic SCM a submit is an all in one task that both commits and pushes the newly made changes all at once.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Submit")]
    public static void ExampleSubmit()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        Task t = Provider.Submit(new ChangeSet(), assets, "Example Description", saveOnly: false);
        t.Wait();
    }
}
```
