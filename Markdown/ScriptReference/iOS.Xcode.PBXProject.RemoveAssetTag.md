---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.RemoveAssetTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.RemoveAssetTag.html"
source_sha256: 8de735ab3c41f9dad321e8478d3b8dfb642952787365d226e18abd0b3472c3c2
---

# [PBXProject](iOS.Xcode.PBXProject.md).RemoveAssetTag

## Declaration

```csharp
public void RemoveAssetTag(string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | The name of the asset tag. |

### Description

Removes an asset tag.

Removes the given asset tag from the list of configured asset tags for all files on all targets, the list of asset tags configured for initial installation and the list of known asset tags in the Xcode project.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_RemoveAssetTag  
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

        // Remove 'exampleTag' asset tag for all files on all targets in the Xcode project
        pbxProject.RemoveAssetTag("exampleTag");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
