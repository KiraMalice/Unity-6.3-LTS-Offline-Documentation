---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlManager-activeVersionControlObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlManager-activeVersionControlObject.html"
source_sha256: 3d7b7936b7a3d72d8187f9eda45221ae71fe29f315fa84e25b0f5f98d100f3d7
---

# [VersionControlManager](VersionControl.VersionControlManager.md).activeVersionControlObject

## Declaration

```csharp
public static VersionControl.VersionControlObject activeVersionControlObject;
```

### Description

The [VersionControlObject](VersionControl.VersionControlObject.md) representing active VCS.

If there is no currently active [VersionControlObject](VersionControl.VersionControlObject.md), this property returns **null**.

```csharp
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

static class Example
{
    [MenuItem("Example/Print Active VCS")]
    static void PrintActiveVCS()
    {
        var vco = VersionControlManager.activeVersionControlObject;
        if (vco != null)
            Debug.Log("Active VCS: " + vco.name);
        else
            Debug.Log("VCS is not activated.");
    }
}
```

Additional resources: [VersionControlManager](VersionControl.VersionControlManager.md), [VersionControlObject](VersionControl.VersionControlObject.md), [Provider](VersionControl.Provider.md).
