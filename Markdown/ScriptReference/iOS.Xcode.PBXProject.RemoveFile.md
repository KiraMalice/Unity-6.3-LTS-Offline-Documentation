---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.RemoveFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.RemoveFile.html"
source_sha256: 1ca2785cc06c206a6a3bb0646d7d3d6c9bc130103c5429a9e348fe8f9c075aa5
---

# [PBXProject](iOS.Xcode.PBXProject.md).RemoveFile

## Declaration

```csharp
public void RemoveFile(string fileGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fileGuid | The GUID of the file or folder reference. |

### Description

Removes the given file from project.

The file is removed from the list of files to build for each native target and also removed from the list of known files.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_RemoveFile  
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

        // Get the file GUID
        string filePath = "Path/To/ExampleFile.txt";
        string fileGuid = pbxProject.FindFileGuidByProjectPath(filePath);

        // Remove the file from project
        pbxProject.RemoveFile(fileGuid);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
