---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageFrameworkToProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageFrameworkToProject.html"
source_sha256: 57d47ec3cb8878b4b6344bc472d74fe2146f3f62a3c3cc84013644fd9aaaa9ec
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddRemotePackageFrameworkToProject

## Declaration

```csharp
public void AddRemotePackageFrameworkToProject(string targetGuid,
string name,
string packageGuid,
bool weak);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such asthe one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| name | The name of the remote package. |
| packageGuid | The GUID of the remote package reference. |
| weak | Whether to set the framework as optional (i.e. weakly linked). When this is true, it means the framework is optional. When this is false, it means the framework is required. |

### Description

Adds a remote package framework dependency for the specified target.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddRemotePackageFrameworkToProject  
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

        // Get the remote package GUID
        string packageGuid = pbxProject.AddRemotePackageReferenceAtVersionUpToNextMinor("https://github.com/apple/swift-system.git", "1.1.0");

        // Add the Remote Package to the Xcode project
        pbxProject.AddRemotePackageFrameworkToProject(pbxProject.GetUnityMainTargetGuid(), "SystemPackage", packageGuid, false);
      
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
