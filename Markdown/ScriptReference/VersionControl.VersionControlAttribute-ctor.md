---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlAttribute-ctor.html"
source_sha256: 6e0e343c839f7d42d5138eb0f0fa3c390c44e25f5c2cab1b92712b7faf2fb7e0
---

# VersionControlAttribute Constructor

## Declaration

```csharp
public VersionControlAttribute(string name,
string displayName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Version control system name. |
| displayName | Version control system display name. |

### Description

Constructs VersionControlAttribute.

Display name is optional. Regular name will be used if not specified.

```csharp
using UnityEditor.VersionControl;

[VersionControl("Custom", "Custom VCS")]
public class CustomVersionControlObject : VersionControlObject
{
}
```

Additional resources: [VersionControlAttribute](VersionControl.VersionControlAttribute.md), [VersionControlObject](VersionControl.VersionControlObject.md), [VersionControlManager](VersionControl.VersionControlManager.md), [VersionControlDescriptor](VersionControl.VersionControlDescriptor.md).
