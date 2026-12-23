---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceAtVersionUpToNextMinor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceAtVersionUpToNextMinor.html"
source_sha256: e83d1c6b5cf611e8ba5ca09fb60e3a97795f74f13a9b4fd6a73415f72da71c85
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddRemotePackageReferenceAtVersionUpToNextMinor

## Declaration

```csharp
public string AddRemotePackageReferenceAtVersionUpToNextMinor(string url,
string version);
```

### Parameters

| Parameter | Description |
| --- | --- |
| url | The URL of the repository. |
| version | The version to use. |

### Returns

**string**
Returns the GUID of the remote package reference.

### Description

Adds a reference to the remote package at the given version and allows updates up to the next minor version.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddRemotePackageReferenceAtVersionUpToNextMinor  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {

        // Stop processing if build target is not iOS
        if (buildTarget != BuildTarget.iOS)
            return;

        // Initialize PBXProject
        string projectPath = PBXProject.GetPBXProjectPath(pathToBuiltProject);
        PBXProject pbxProject = new PBXProject();
        pbxProject.ReadFromFile(projectPath);

        // Get the GUID you want to add the package to
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Get the GUID of the Remote Package using the URL and minor version
        string packageGuid = pbxProject.AddRemotePackageReferenceAtVersionUpToNextMinor("https://github.com/apple/swift-system.git", "1.2.0");

        // Add the package to the Xcode project
        pbxProject.AddRemotePackageFrameworkToProject(pbxProject.GetUnityMainTargetGuid(), "SystemPackage", packageGuid, false);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
