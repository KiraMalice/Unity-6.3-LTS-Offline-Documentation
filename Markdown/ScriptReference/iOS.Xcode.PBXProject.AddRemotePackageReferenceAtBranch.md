---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceAtBranch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceAtBranch.html"
source_sha256: 3ed61b6b2e83de631880483af8f934d47928d242a8022894fb4b59c9597a2083
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddRemotePackageReferenceAtBranch

## Declaration

```csharp
public string AddRemotePackageReferenceAtBranch(string url,
string branch);
```

### Parameters

| Parameter | Description |
| --- | --- |
| url | The URL of the repository. |
| branch | The name of the branch in the repository. |

### Returns

**string**
Returns the GUID of the remote package reference.

### Description

Adds a reference to the remote package at the given branch.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddRemotePackageReferenceAtBranch  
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

        // Get GUID you want to add the package to
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Get the GUID of the Remote Package using the URL and branch
        string packageGuid = pbxProject.AddRemotePackageReferenceAtBranch("https://github.com/apple/swift-system.git", "main");

        // Add the package to the Xcode project
        pbxProject.AddRemotePackageFrameworkToProject(pbxProject.GetUnityMainTargetGuid(), "SystemPackage", packageGuid, false);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
