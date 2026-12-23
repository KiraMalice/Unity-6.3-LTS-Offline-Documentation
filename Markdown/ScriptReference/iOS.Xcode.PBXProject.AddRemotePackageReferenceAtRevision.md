---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceAtRevision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceAtRevision.html"
source_sha256: 160ef5edbcedb4a181a5d55e1068f1832bec0919efc7d305ea62181027e5d798
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddRemotePackageReferenceAtRevision

## Declaration

```csharp
public string AddRemotePackageReferenceAtRevision(string url,
string revision);
```

### Parameters

| Parameter | Description |
| --- | --- |
| url | The URL of the repository. |
| revision | The ID of the commit. |

### Returns

**string**
Returns the GUID of the remote package reference.

### Description

Adds a reference to the remote package at the given revision.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddRemotePackageReferenceAtRevision  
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

        // Get the GUID of the Remote Package using the URL and revision
        string packageGuid = pbxProject.AddRemotePackageReferenceAtRevision("https://github.com/apple/swift-system.git", "403776dc2aa36b585b0bd5e78d2313e2c59163b8");

        // Add the package to the Xcode project
        pbxProject.AddRemotePackageFrameworkToProject(pbxProject.GetUnityMainTargetGuid(), "SystemPackage", packageGuid, false);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
