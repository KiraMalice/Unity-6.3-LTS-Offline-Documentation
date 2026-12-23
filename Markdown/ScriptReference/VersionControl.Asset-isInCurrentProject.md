---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Asset-isInCurrentProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Asset-isInCurrentProject.html"
source_sha256: aac5d0bfa553eb07d5ed5aaa7c297a5f278bc686363f07634f8c80b5f26dec51
---

# [Asset](VersionControl.Asset.md).isInCurrentProject

## Declaration

```csharp
public bool isInCurrentProject;
```

### Description

Returns true if the asset file exists and is in the current project.

Returns false if the asset file does not exist. Multiple projects and files outside of the current project could be stored in version control. This method can be used to identify which verison controlled assets belong to the current project.
