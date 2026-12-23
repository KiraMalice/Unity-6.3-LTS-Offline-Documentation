---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddFileToBuildWithFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddFileToBuildWithFlags.html"
source_sha256: f4a3e54a35a9a60e354769e82e93882712a7774a97a2a460479ed0de2d304f20
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddFileToBuildWithFlags

## Declaration

```csharp
public void AddFileToBuildWithFlags(string targetGuid,
string fileGuid,
string compileFlags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| fileGuid | The file GUID returned by [AddFile](iOS.Xcode.PBXProject.AddFile.md) or [AddFolderReference](iOS.Xcode.PBXProject.AddFolderReference.md). |
| compileFlags | Compile flags to use. |

### Description

Configure a file for building for the given target with specific compiler flags.

The function is equivalent to [AddFileToBuild](iOS.Xcode.PBXProject.AddFileToBuild.md) except that the compile flags are specified.
In projects containing multiple native targets, you can configure a single file or folder reference to build in all, some, or none of the targets. The file or folder reference is added to appropriate build section depending on the file extension.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddFileToBuildWithFlags  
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

        // Get the GUID for Main target
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Specify the file path you want to add to the Xcode project
        string filePath = Path.Combine(Application.dataPath, "Resources/ScriptFile.mm");

        // Add the file to 'Resources' subfolder in the Xcode project
        string fileGuid = pbxProject.AddFile(filePath, "Resources/ScriptFile.mm");

        // Add the file to build and specify the compile flags
        pbxProject.AddFileToBuildWithFlags(mainTargetGuid, fileGuid, "-exampleFlag");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
