---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.OpenProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.OpenProject.html"
source_sha256: 2cbd2f7ac6e730de6400dc5112543b0415444e3ec6b762e8b9ff267338a749a8
---

# [EditorApplication](EditorApplication.md).OpenProject

## Declaration

```csharp
public static void OpenProject(string projectPath,
params string[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| projectPath | The path of a project to open. |
| args | Arguments to pass to command line. |

### Description

Open another project.

Note that this function will not exit immediately. It will open another project after executing function returns.
