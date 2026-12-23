---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceWithVersionRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddRemotePackageReferenceWithVersionRange.html"
source_sha256: ebcea2437d0b14374c5276caa7f7c7b79f987a7054fcf046eab2df3c6b5c26b2
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddRemotePackageReferenceWithVersionRange

## Declaration

```csharp
public string AddRemotePackageReferenceWithVersionRange(string url,
string minVersion,
string maxVersion);
```

### Parameters

| Parameter | Description |
| --- | --- |
| url | The URL of the repository. |
| minVersion | The minimum version to allow updates from. |
| maxVersion | The maximum version to allow updates to. |

### Returns

**string**
Returns the GUID of the remote package reference.

### Description

Adds a reference to the remote package and allows updates in the given version range.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddRemotePackageReferenceWithVersionRange  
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

        // Get the GUID of the Remote Package using the URL, minimum and maximum allowed versions
        string packageGuid = pbxProject.AddRemotePackageReferenceWithVersionRange("https://github.com/apple/swift-system.git", "1.2.0", "1.3.0");

        // Add the package to the Xcode project
        pbxProject.AddRemotePackageFrameworkToProject(pbxProject.GetUnityMainTargetGuid(), "SystemPackage", packageGuid, false);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
