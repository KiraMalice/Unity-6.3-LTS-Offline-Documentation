---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-projectWindowChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-projectWindowChanged.html"
source_sha256: 22b12cb903508ce36c79dc372215bd39679cd92f2671b0e478fe0150162baa9a
---

**Method group is Obsolete**

# [EditorApplication](EditorApplication.md).projectWindowChanged

## Declaration

```csharp
Obsolete 

public static EditorApplication.CallbackFunction projectWindowChanged;
```

### Description

Callback raised whenever the state of the Project window changes.

This callback is raised whenever the state of the Unity Editor's Project window changes - for example, when an Asset is created, removed, renamed or or reparented. This example is not exhaustive; any Asset change or folder re-arrangement that is reflected in the Project window triggers this callback.
