---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.Extensions.PBXProjectExtensions.AddExternalProjectDependency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.Extensions.PBXProjectExtensions.AddExternalProjectDependency.html"
source_sha256: 0843f5948f3b2cf02969b548ac152c008e77cd3d2ecc5d2399041ff3838bb529
---

# [PBXProjectExtensions](iOS.Xcode.Extensions.PBXProjectExtensions.md).AddExternalProjectDependency

## Declaration

```csharp
public static void AddExternalProjectDependency(iOS.Xcode.PBXProject proj,
string path,
string projectPath,
iOS.Xcode.PBXSourceTree sourceTree);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path to the external Xcode project (the .xcodeproj file). |
| projectPath | The project path to the new project. |
| sourceTree | The source tree the path is relative to. The [PBXSourceTree.Group](iOS.Xcode.PBXSourceTree.Group.md) tree is not supported. |

### Description

Adds an external project dependency to the project.
