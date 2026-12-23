---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.SetCompileFlagsForFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.SetCompileFlagsForFile.html"
source_sha256: 418a264f7f6afd6969a3fedc13c8fc6c14f420fbab3e7f17e744244e2abf14bd
---

# [PBXProject](iOS.Xcode.PBXProject.md).SetCompileFlagsForFile

## Declaration

```csharp
public void SetCompileFlagsForFile(string targetGuid,
string fileGuid,
List<string> compileFlags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| fileGuid | The GUID of the file. |
| compileFlags | The list of compile flags or null if the flags should be unset. |

### Description

Sets the compilation flags for the given file in the given target.

```csharp
using UnityEditor;
using System.Collections.Generic;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;
using System;

public class Sample_SetCompileFlagsForFile  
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
        string targetGuid = pbxProject.GetUnityFrameworkTargetGuid();

        // Specify the file path you want to get compile flags of (within the Xcode project)
        string filePath = "Plugins/ExampleFile.mm";

        // Retrieve the file GUID using the file path
        string fileGuid = pbxProject.FindFileGuidByProjectPath(filePath);

        // Get the compile flags for the specified file
        string[] compileFlags = pbxProject.GetCompileFlagsForFile(targetGuid, fileGuid).ToArray();
        
        // Check if the file already has a compile flag you want to specify
        string customCompileFlag = "exampleFlag";
        if (Array.IndexOf(compileFlags, customCompileFlag) <  0)
        {
            // Add the compile flag if it doesn't
            pbxProject.SetCompileFlagsForFile(targetGuid, fileGuid, new List<string> (){customCompileFlag});
        }

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
