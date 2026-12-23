---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlAttribute.html"
source_sha256: 8289f36df17fef7d7ae6dc347039e42e62205da1f515ccc3782d4f9bfb798abb
---

# VersionControlAttribute

class in
UnityEditor.VersionControl

## Declaration

```csharp

```

### Description

Allows you to mark a class as a version control system object.

This attribute enables Unity to detect custom VCS implementations. Your VCS object must also derive from [VersionControlObject](VersionControl.VersionControlObject.md).

```csharp
using UnityEditor.VersionControl;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject
{
}
```

VCS object [name](VersionControl.VersionControlAttribute-name.md) must be unique within Unity project.  
  
Additional resources: [VersionControlObject](VersionControl.VersionControlObject.md), [VersionControlManager](VersionControl.VersionControlManager.md), [VersionControlDescriptor](VersionControl.VersionControlDescriptor.md).

### Properties

| Property | Description |
| --- | --- |
| [displayName](VersionControl.VersionControlAttribute-displayName.md) | Version control system display name. |
| [name](VersionControl.VersionControlAttribute-name.md) | Version control system name. |

### Constructors

| Constructor | Description |
| --- | --- |
| [VersionControlAttribute](VersionControl.VersionControlAttribute-ctor.md) | Constructs VersionControlAttribute. |
