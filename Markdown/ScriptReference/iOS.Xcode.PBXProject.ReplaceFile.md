---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.ReplaceFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.ReplaceFile.html"
source_sha256: f8cb1027064cfc13615929c264f0dcf01a81d8febbc6de54ea1d534ba529ca10
---

# [PBXProject](iOS.Xcode.PBXProject.md).ReplaceFile

## Declaration

```csharp
public void ReplaceFile(string fileGuid,
string path,
iOS.Xcode.PBXSourceTree source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fileGuid | The GUID of the file reference. |
| path | The physical path to the new file on the filesystem. |
| source | The source tree the path is relative to. By default it's [PBXSourceTree.Source](iOS.Xcode.PBXSourceTree.Source.md). The [PBXSourceTree.Group](iOS.Xcode.PBXSourceTree.Group.md) tree is not supported. |

### Description

Replaces a specified file with a new file.

The path to the specified file is replaced and the GUID of the old file is preserved.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_ReplaceFile  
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

        // Get the target GUID
        string targetGuid = pbxProject.GetUnityMainTargetGuid();

        // Get the GUID of the existing file you want to replace
        string existingFilePath = "Resources/oldExampleFile.txt";
        string existingFileGuid = pbxProject.FindFileGuidByProjectPath(existingFilePath);

        // Add the new file and get the GUID
        string newFilePath = "path/to/your/newExampleFile.txt";
        string newFileGuid = pbxProject.AddFile(newFilePath, "Resources/newExampleFile.txt", PBXSourceTree.Source);

        // Replace the existing file with the new file
        pbxProject.ReplaceFile(existingFileGuid, newFileGuid);
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
