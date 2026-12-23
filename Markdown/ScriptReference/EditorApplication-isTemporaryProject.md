---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-isTemporaryProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-isTemporaryProject.html"
source_sha256: e9bcaff485ad2e0f091bd45c89f678694cf38979c7601a5ee807d509c74446ab
---

# [EditorApplication](EditorApplication.md).isTemporaryProject

## Declaration

```csharp
public static bool isTemporaryProject;
```

### Description

Returns true if the current project was created as a temporary project.

A temporary project is one that was created using the "-temporary" command line argument. It is located in a temporary location in the filesystem (e.g. the user's TEMP or TMPDIR folder), and when closing the project the user will be prompted to select a permanent location for the project that it will be moved to.  
  
Additional resources: [EditorApplication.SetTemporaryProjectKeepPath](EditorApplication.SetTemporaryProjectKeepPath.md).
