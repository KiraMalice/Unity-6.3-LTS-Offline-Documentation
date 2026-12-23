---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlObject.Refresh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlObject.Refresh.html"
source_sha256: 37fd2c608bb54fba46e238c6041feac1a8c340392cc6d00829da1c17e201f887
---

# [VersionControlObject](VersionControl.VersionControlObject.md).Refresh

## Declaration

```csharp
public void Refresh();
```

### Description

Called when the cached state should be discarded and the new state should be retrieved from the underlying VCS.

Unity calls this method when it regains application focus. The user might have made some changes to the state of version-controlled files outside of Unity and so your [VersionControlObject](VersionControl.VersionControlObject.md) should retrieve the updated state. Do not overwrite this method if there's no cached state to update.

```csharp
using UnityEditor.VersionControl;
using UnityEngine;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject
{
    public override void Refresh()
    {
        Debug.Log("Custom VCS refresh.");
    }
}
```

Additional resources: [VersionControlObject](VersionControl.VersionControlObject.md).
