---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddFileToBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddFileToBuild.html"
source_sha256: 94db09e953c60a547cd7d7c89a4bea15be1e108844d0c7edc46aa781fab2b343
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddFileToBuild

## Declaration

```csharp
public void AddFileToBuild(string targetGuid,
string fileGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [GetUnityFrameworkTargetGuid](iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.md). |
| fileGuid | The file GUID returned by [AddFile](iOS.Xcode.PBXProject.AddFile.md) or [AddFolderReference](iOS.Xcode.PBXProject.AddFolderReference.md). |

### Description

Configure a file to build for the given native target.

In projects containing multiple native targets, you can configure a single file or folder reference to build in all, some, or none of the targets. The file or folder reference is added to appropriate build section depending on the file extension.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddFileToBuild  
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
        string filePath = Path.Combine(Application.dataPath, "Resources/InputFile.txt");

        // Add the file to 'Resources' subfolder in the Xcode project
        string fileGuid = pbxProject.AddFile(filePath, "Resources/InputFile.txt");

        // Add the file to build
        pbxProject.AddFileToBuild(mainTargetGuid, fileGuid);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
