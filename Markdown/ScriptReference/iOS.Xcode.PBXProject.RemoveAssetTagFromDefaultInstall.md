---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.RemoveAssetTagFromDefaultInstall.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.RemoveAssetTagFromDefaultInstall.html"
source_sha256: 5a4635e3a8402a0e118630223234eadf8f1ab0c2773d880b987838dea5929555
---

# [PBXProject](iOS.Xcode.PBXProject.md).RemoveAssetTagFromDefaultInstall

## Declaration

```csharp
public void RemoveAssetTagFromDefaultInstall(string targetGuid,
string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| tag | The name of the asset tag. |

### Description

Removes the asset tag from the list of tags to download during initial installation.

The function does nothing if the tag isn't already configured for downloading during initial installation.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_RemoveAssetTagFromDefaultInstall  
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

        // Get GUID for Main target
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();
                
        // Remove the Asset Tag from list of tags to be downloaded during initial installation
        pbxProject.RemoveAssetTagFromDefaultInstall(mainTargetGuid, "exampleTag");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
