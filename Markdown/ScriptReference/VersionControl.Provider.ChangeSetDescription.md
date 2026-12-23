---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.ChangeSetDescription.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.ChangeSetDescription.html"
source_sha256: 040ca6c6ccae57b259f6431ff5519fa538fabb639c34ec908e938df69a3f1af9
---

# [Provider](VersionControl.Provider.md).ChangeSetDescription

## Declaration

```csharp
public static VersionControl.Task ChangeSetDescription(VersionControl.ChangeSet changeset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| changeset | Changeset to query description of. |

### Description

Given a changeset only containing the changeset ID, this will start a task for quering the description of the changeset.

The resulting description can be retrieved using the task's "text" property.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Changeset Description")]
    static void ExampleChangeSetDescription()
    {
        AssetList assets = new AssetList();
        ChangeSet changeset = new ChangeSet("Unknown Description", "1111");
        Task t = Provider.ChangeSetDescription(changeset);
        t.Wait();
        Debug.Log(t.text);
    }
}
```

The code above will check the description of the changeset with the ID of "1111" and output it to the console.
