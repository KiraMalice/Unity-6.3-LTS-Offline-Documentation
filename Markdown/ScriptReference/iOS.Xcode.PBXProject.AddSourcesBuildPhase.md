---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddSourcesBuildPhase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddSourcesBuildPhase.html"
source_sha256: fd1505de6f0df92b1deb46e7cfb017051ebc94fbe11693d9074e147cd21e4568
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddSourcesBuildPhase

## Declaration

```csharp
public string AddSourcesBuildPhase(string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |

### Returns

**string**
Returns the GUID of the new phase.

### Description

Creates a new sources build phase for a given target.

If the sources build phase is already configured for the target, the function returns the existing phase. The new phase is placed at the end of the list of build phases configured for the target.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddSourcesBuildPhase  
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

        // Get the GUID you want to add the Sources Build Phase to
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Add the Sources Build Phase to that target
        pbxProject.AddResourcesBuildPhase(mainTargetGuid);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
