---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager-ctor.html"
source_sha256: 98539dcbe9a7edbf5e4e4fd96d3c65aa71b6e2545e2eb93c07a93dbc809bd327
---

# ProjectCapabilityManager Constructor

## Declaration

```csharp
public ProjectCapabilityManager(string pbxProjectPath,
string entitlementFilePath,
string targetName,
string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pbxProjectPath | The project path provided by [IPostprocessBuildWithReport.OnPostprocessBuild](Build.IPostprocessBuildWithReport.OnPostprocessBuild.md). |
| entitlementFileName | Name of the entitlements file. |
| targetName | Name of the target project. |
| targetGuid | The GUID of the target as returned by [PBXProject.TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md) |

### Description

Creates a new ProjectCapabilityManager object.

**Note**: To use this method, you need to provide either a `targetName` or a `targetGuid`. If you provide both or none, Unity throws an exception.
