---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-wsaSubtarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-wsaSubtarget.html"
source_sha256: 88c7443b4247c09ef47d89ac7f2bf5c80f28ab6717c58fbd1cbd95a7f1ad406b
---

**Method group is Obsolete**

# [EditorUserBuildSettings](EditorUserBuildSettings.md).wsaSubtarget

## Declaration

```csharp
Obsolete 

public static WSASubtarget wsaSubtarget;
```

### Description

Sets and gets target device type for the application to run on when building to Windows Store platform.

Default is to target "any device", which results in poorer settings choices for any particular device type but works on all of them. Choosing any particular device type will optimize settings for that device type, but may cause application to not function properly when run on another device type.
