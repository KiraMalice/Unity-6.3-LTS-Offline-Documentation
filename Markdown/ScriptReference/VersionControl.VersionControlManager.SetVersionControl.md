---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlManager.SetVersionControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlManager.SetVersionControl.html"
source_sha256: a03b2b124ec2c4195161992c92ede2db7bc7a07429fb38fd166cc3de829eebc0
---

# [VersionControlManager](VersionControl.VersionControlManager.md).SetVersionControl

## Declaration

```csharp
public static bool SetVersionControl(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Unique version control system name. |

### Returns

**bool**
Returns **true** if VCS has been activated. **false** otherwise.

### Description

Sets the active version control system.

If a different VCS was previously active, it will be deactivated. You can use the [versionControlDescriptors](VersionControl.VersionControlManager-versionControlDescriptors.md) property to retrieve all the available version control systems. You can check the newly activated [VersionControlObject](VersionControl.VersionControlObject.md) by using the [activeVersionControlObject](VersionControl.VersionControlManager-activeVersionControlObject.md) property.

```csharp
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

static class Example
{
    [MenuItem("Example/Set Custom VCS")]
    static void SetCustomVCS()
    {
        if (!VersionControlManager.SetVersionControl("Custom"))
            Debug.LogWarning("Failed to set custom VCS.");
    }
}
```

Additional resources: [VersionControlManager](VersionControl.VersionControlManager.md), [VersionControlObject](VersionControl.VersionControlObject.md), [VersionControlDescriptor](VersionControl.VersionControlDescriptor.md), [Provider](VersionControl.Provider.md).
