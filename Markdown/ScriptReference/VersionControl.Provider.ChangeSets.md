---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.ChangeSets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.ChangeSets.html"
source_sha256: b49443da3cc6e0873cbf2808d537fc787075601f291294bada385f33bb3c2575
---

# [Provider](VersionControl.Provider.md).ChangeSets

## Declaration

```csharp
public static VersionControl.Task ChangeSets();
```

### Description

Gets a list of pending changesets owned by the current user.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Changesets")]
    static void ExampleChangeSets()
    {
        Task t = Provider.ChangeSets();
        t.Wait();
        t.changeSets.ForEach(changeset => Debug.Log(changeset.id + " : " + changeset.description));
    }
}
```

The code above will output all of the currently active changesets to the console.
