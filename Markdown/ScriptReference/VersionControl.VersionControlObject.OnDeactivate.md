---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlObject.OnDeactivate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlObject.OnDeactivate.html"
source_sha256: 05509f73dbf0b2f9c979e32add166b05566cdc3b163688d59455ae238f160f61
---

# [VersionControlObject](VersionControl.VersionControlObject.md).OnDeactivate

## Declaration

```csharp
public void OnDeactivate();
```

### Description

Called when your version control system is deactivated.

This happens when the user selects a different VCS from Version Control settings window, or if it gets deactivated from script, or when the Editor is closed.  
  
Unity calls this method to inform [VersionControlObject](VersionControl.VersionControlObject.md) that it's no longer active and VCS operations such as checkout or submit should no longer be performed.

```csharp
using UnityEditor.VersionControl;
using UnityEngine;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject
{
    public override void OnActivate()
    {
        Debug.Log("Custom VCS activated.");
    }

    public override void OnDeactivate()
    {
        Debug.Log("Custom VCS deactivated.");
    }
}
```

Additional resources: [VersionControlObject](VersionControl.VersionControlObject.md).
