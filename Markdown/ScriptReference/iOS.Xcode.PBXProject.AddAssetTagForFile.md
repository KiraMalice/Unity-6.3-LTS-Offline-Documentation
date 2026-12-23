---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddAssetTagForFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddAssetTagForFile.html"
source_sha256: 448066ffd4e74838297fd9b1d8747920b0901c3792e7fc2f8378ec86c6ef24a5
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddAssetTagForFile

## Declaration

```csharp
public void AddAssetTagForFile(string targetGuid,
string fileGuid,
string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| fileGuid | The GUID of the file. |
| tag | The name of the asset tag. |

### Description

Adds an asset tag for the given file.

The asset tags identify resources that are downloaded via On Demand Resources functionality. A request for a specific tag initiates the download of all files, configured for that tag.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddAssetTagForFile  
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

        // Get the main target GUID
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Add the file you want to specify the Tag for to the Xcode project
        string filePath = Path.Combine(Application.dataPath, "Resources/InputFile.txt");
        string fileGuid = pbxProject.AddFile(filePath, "Resources/InputFile.txt");
        pbxProject.AddFileToBuild(mainTargetGuid, fileGuid);

        // Add the Asset Tag for that file
        pbxProject.AddAssetTagForFile(mainTargetGuid, fileGuid, "exampleTag");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
