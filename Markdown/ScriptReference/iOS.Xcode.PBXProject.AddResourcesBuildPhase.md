---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddResourcesBuildPhase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddResourcesBuildPhase.html"
source_sha256: 8fcd573afebc5e879c1ab2f5570ccd215e5554209e55fde97412e0eb40153233
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddResourcesBuildPhase

## Declaration

```csharp
public string AddResourcesBuildPhase(string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |

### Returns

**string**
Returns the GUID of the new phase.

### Description

Creates a new resources build phase for a given target.

If the resources build phase is already configured for a target, the function returns the existing phase. The new phase is placed at the end of the list of build phases configured for the target.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddResourcesBuildPhase  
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

        // Get the GUID you want to add the Resoure Build Phase to
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Add the Resource Build Phase to that target
        pbxProject.AddResourcesBuildPhase(mainTargetGuid);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
