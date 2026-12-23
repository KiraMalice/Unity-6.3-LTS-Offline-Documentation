---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlManager-versionControlDescriptors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlManager-versionControlDescriptors.html"
source_sha256: 7d779fe99eb6293531d39f4332f9d8eb4bddc377d36f23eb5db1f5f5ee7d0321
---

# [VersionControlManager](VersionControl.VersionControlManager.md).versionControlDescriptors

## Declaration

```csharp
public static VersionControlDescriptor[] versionControlDescriptors;
```

### Description

An array containing all available version control systems.

Each [VersionControlDescriptor](VersionControl.VersionControlDescriptor.md) contains a unique VCS name. You can pass the VCS name to [SetVersionControl](VersionControl.VersionControlManager.SetVersionControl.md) to activate that VCS.

```csharp
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

static class Example
{
    [MenuItem("Example/Print Available VCS")]
    static void PrintAvailableVCS()
    {
        var message = "Available version control systems:";
        foreach (var descriptor in VersionControlManager.versionControlDescriptors)
            message += " " + descriptor.displayName;
        Debug.Log(message);
    }
}
```

Additional resources: [VersionControlManager](VersionControl.VersionControlManager.md), [VersionControlObject](VersionControl.VersionControlObject.md), [VersionControlDescriptor](VersionControl.VersionControlDescriptor.md).
