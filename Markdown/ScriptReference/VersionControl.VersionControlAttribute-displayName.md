---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlAttribute-displayName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlAttribute-displayName.html"
source_sha256: f82083072984a1207c9f3e21aa72be7b040106c7d05dacbbd02d6c0c2f7966f2
---

# [VersionControlAttribute](VersionControl.VersionControlAttribute.md).displayName

## Declaration

```csharp
public string displayName;
```

### Description

Version control system display name.

Can be localized. Used in UI.

```csharp
using UnityEditor.VersionControl;
using UnityEngine;

public class CustomVersionControlAttribute : VersionControlAttribute
{
    static string GetDisplayName()
    {
        return $"Custom ({Application.systemLanguage})";
    }

    public CustomVersionControlAttribute()
        : base("Custom", GetDisplayName())
    {
    }
}

[CustomVersionControl]
public class CustomVersionControlObject : VersionControlObject
{
}
```

Additional resources: [VersionControlAttribute](VersionControl.VersionControlAttribute.md), [VersionControlObject](VersionControl.VersionControlObject.md), [VersionControlManager](VersionControl.VersionControlManager.md), [VersionControlDescriptor](VersionControl.VersionControlDescriptor.md).
