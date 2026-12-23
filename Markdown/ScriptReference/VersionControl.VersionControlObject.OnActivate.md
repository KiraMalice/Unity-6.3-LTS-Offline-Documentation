---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlObject.OnActivate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlObject.OnActivate.html"
source_sha256: 4ba2e41b3b435311722723dbabddf0b526efdbcb714b62a74be77f59d59cbc11
---

# [VersionControlObject](VersionControl.VersionControlObject.md).OnActivate

## Declaration

```csharp
public void OnActivate();
```

### Description

Called when your version control system is activated.

This happens when user selects new VCS from Version Control settings window, when it gets activated from script, or during Unity startup.  
  
Unity calls this method to inform your [VersionControlObject](VersionControl.VersionControlObject.md) that it's now active and that it's safe to perform VCS operations such as checkout or submit.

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
