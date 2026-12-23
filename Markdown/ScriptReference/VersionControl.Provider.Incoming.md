---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Incoming.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Incoming.html"
source_sha256: 501d0bcac6b04eb838777e2f4c5bb289bd02768d1b7b98d1d68566aa3e575809
---

# [Provider](VersionControl.Provider.md).Incoming

## Declaration

```csharp
public static VersionControl.Task Incoming();
```

### Description

Starts a task that queries the version control server for incoming changes.

The task returns the incoming changesets which then can be accessed through the task's [Task.changeSets](VersionControl.Task-changeSets.md) property once it has been completed.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Incoming")]
    public static void ExampleIncoming()
    {
        ChangeSets exampleChangesets = new ChangeSets();
        ChangeSet exampleChangeset = new ChangeSet();
        Task t1 = Provider.Incoming();
        t1.Wait();
        exampleChangesets = t1.changeSets;
        exampleChangeset = exampleChangesets[0];
        Task t2 = Provider.IncomingChangeSetAssets(exampleChangeset);
        t2.Wait();
        t2.assetList.ForEach(asset => Debug.Log(asset.name + " " + asset.state.ToString()));
    }
}
```

The code above fetches the incoming changesets using [Provider.Incoming](VersionControl.Provider.Incoming.md) and parses it to [Provider.IncomingChangeSetAssets](VersionControl.Provider.IncomingChangeSetAssets.md) in order to output the incoming asset file names and their status.
