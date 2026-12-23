---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.ChangeSetStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.ChangeSetStatus.html"
source_sha256: b2ccc6cc78d31acf6e9d4e77d812ab1722b0347d2f574b5904d4ab908072ae13
---

# [Provider](VersionControl.Provider.md).ChangeSetStatus

## Declaration

```csharp
public static VersionControl.Task ChangeSetStatus(VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task ChangeSetStatus(string changesetID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| changeset | Changeset to query for assets. |
| changesetID | ChangesetID to query for assets. |

### Description

Retrieves a list of assets belonging to a changeset.

This is intended to work only with outgoing changesets. Use [Provider.IncomingChangeSetAssets](VersionControl.Provider.IncomingChangeSetAssets.md) if you would like to retrieve assets from incoming changesets.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("VersionControl/ChangeSetStatus")]
    static void ExampleChangeSetStatus()
    {
        Task t = Provider.ChangeSetStatus("1111");
        t.Wait();
        t.assetList.ForEach(asset => Debug.Log(asset.name + " " + asset.state.ToString()));
    }
}
```

The code above will output a full list of the asset names as well as their version control states for the given changelist "1111".
