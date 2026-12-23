---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddPublicHeaderToBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddPublicHeaderToBuild.html"
source_sha256: 4b7c2a3e04616daa5aeb783f5e601b56251da516c96187e3e40494264683460a
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddPublicHeaderToBuild

## Declaration

```csharp
public void AddPublicHeaderToBuild(string targetGuid,
string fileGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| fileGuid | The file GUID returned by [AddFile](iOS.Xcode.PBXProject.AddFile.md) or [AddFolderReference](iOS.Xcode.PBXProject.AddFolderReference.md). |

### Description

Configures a file for building for the given native target as a public header.

In projects containing multiple native targets, you can configure a file to build in all, some, or, none of the targets. The file reference is added to appropriate build section.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddPublicHeaderToBuild  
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

        // Get the GUID of the target you want to add the Headers Build Phase to
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Add Headers Build Phase
        pbxProject.AddHeadersBuildPhase(mainTargetGuid);

        // Add the header file to the project and add it to Public Headers Build Phase
        string headerGuid = pbxProject.AddFile("exampleHeader.h", "Headers/exampleHeader.h", PBXSourceTree.Source);
        pbxProject.AddPublicHeaderToBuild(mainTargetGuid, headerGuid);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
