---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.SetTeamId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.SetTeamId.html"
source_sha256: 9445694f4795b8d7b7634f58684d2ee3c236724fa8fec8b2eee6f19e83e21bf5
---

# [PBXProject](iOS.Xcode.PBXProject.md).SetTeamId

## Declaration

```csharp
public void SetTeamId(string targetGuid,
string teamId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| teamId | The code signing team ID to be used for this target. |

### Description

Sets the Team ID of an Xcode project.

Use the [Apple developer site](https://developer.apple.com/account/#/membership) to find your Team ID.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_SetTeamId  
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
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Set team ID for selected target by specifying the 10-character ID string
        pbxProject.SetTeamId(mainTargetGuid, "A1B2C3D4F5");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
