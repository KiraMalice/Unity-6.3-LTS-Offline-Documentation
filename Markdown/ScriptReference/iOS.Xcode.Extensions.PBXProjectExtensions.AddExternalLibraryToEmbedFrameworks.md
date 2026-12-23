---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.Extensions.PBXProjectExtensions.AddExternalLibraryToEmbedFrameworks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.Extensions.PBXProjectExtensions.AddExternalLibraryToEmbedFrameworks.html"
source_sha256: 2068833416de1e150fbfd88322cf505417299cb6ffb0f984c73599c200ccf900
---

# [PBXProjectExtensions](iOS.Xcode.Extensions.PBXProjectExtensions.md).AddExternalLibraryToEmbedFrameworks

## Declaration

```csharp
public static void AddExternalLibraryToEmbedFrameworks(iOS.Xcode.PBXProject proj,
string targetGuid,
string filename,
string remoteFileGuid,
string projectPath,
string remoteInfo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target that depends on the embedded framework library you are adding. |
| filename | The library file name. |
| remoteFileGuid | The GUID of the library target in the external project. |
| projectPath | The path to the external project. This must match the path you use for this parameter in AddExternalProjectDependency. |

### Description

Adds a library from the external project to the embedded frameworks list.
