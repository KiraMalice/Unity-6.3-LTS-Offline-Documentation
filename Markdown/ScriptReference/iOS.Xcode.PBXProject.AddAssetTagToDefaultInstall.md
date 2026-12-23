---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddAssetTagToDefaultInstall.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddAssetTagToDefaultInstall.html"
source_sha256: b8f59ef62e78ccef493b6fdd09edd388038c0b752c4a9678bdc5cc181c8169ab
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddAssetTagToDefaultInstall

## Declaration

```csharp
public void AddAssetTagToDefaultInstall(string targetGuid,
string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| tag | The name of the asset tag. |

### Description

Adds the asset tag to the list of tags to download during initial installation.

**Note**: The function does nothing if there are no files that use the given asset tag across the project.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.iOS.Xcode;
using UnityEditor.Callbacks;
using System.IO;

public class Sample_AddAssetTagToDefaultInstall  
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

        // Get GUID for the Main target
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Add the Asset Tag to list of tags to be downloaded during initial installation
        // Note that the function does not add the asset tag if there are no files in the project using it
        pbxProject.AddAssetTagToDefaultInstall(mainTargetGuid, "exampleTag");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
