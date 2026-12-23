---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceAtVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceAtVersion.html"
source_sha256: 025f7f691a5afa4ac87a1808ec549a6cff532cb8d63c5743dab59ce4bd085b29
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddRemotePackageReferenceAtVersion

## Declaration

```csharp
public string AddRemotePackageReferenceAtVersion(string url,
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

Adds a reference to the remote package at the given version.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddRemotePackageReferenceAtVersion  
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

        // Get the GUID of the Remote Package using the URL and specific version
        string packageGuid = pbxProject.AddRemotePackageReferenceAtVersion("https://github.com/apple/swift-system.git", "1.2.1");

        // Add the package to the Xcode project
        pbxProject.AddRemotePackageFrameworkToProject(pbxProject.GetUnityMainTargetGuid(), "SystemPackage", packageGuid, false);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
