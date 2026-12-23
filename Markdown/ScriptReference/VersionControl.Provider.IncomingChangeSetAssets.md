---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.IncomingChangeSetAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.IncomingChangeSetAssets.html"
source_sha256: af6b59e86f6deedddb4645f0a580c90c8770f09c9141c87e9ba3512501067ae9
---

# [Provider](VersionControl.Provider.md).IncomingChangeSetAssets

## Declaration

```csharp
public static VersionControl.Task IncomingChangeSetAssets(VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task IncomingChangeSetAssets(string changesetID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| changeset | Incoming changeset. |
| changesetID | Incoming changesetid. |

### Description

Given an incoming changeset this will start a task to query the version control server for which assets are part of the changeset.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/ChangeSetAssets")]
    public static void ExampleChangeSetAssets()
    {
        Task t1 = Provider.IncomingChangeSetAssets("1111");
        t1.Wait();
        t1.assetList.ForEach(asset => Debug.Log(asset.name + " " + asset.state.ToString()));
    }
}
```

The code above will return the names and version control states for the assets belonging to the "1111" incoming changeset.
