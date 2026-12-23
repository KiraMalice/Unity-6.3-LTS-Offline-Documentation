---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetBuildPhaseName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetBuildPhaseName.html"
source_sha256: c3b57b8c34c06316a959ae17f885e215b2fb4dc70630baf4baaf192906fc8155
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetBuildPhaseName

## Declaration

```csharp
public string GetBuildPhaseName(string phaseGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| phaseGuid | GUID of the phase. |

### Returns

**string**
The build phase name if it's defined.

### Description

Returns the name of the build phase with the specified GUID.

For shell script and copy file build phases, the name is returned. For all the other phases, the type is returned. This is the same behavior as [GetBuildPhaseType](iOS.Xcode.PBXProject.GetBuildPhaseType.md). If a phase with the given GUID isn't available, Null is returned.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetBuildPhaseName  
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

        // Get the GUID of the target you want
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Retrieve the GUIDs of all Build Phases for the target and print their names to the Console
        string[] buildPhases = pbxProject.GetAllBuildPhasesForTarget(mainTargetGuid);
        foreach (string phaseGuid in buildPhases)
        {
            string phaseName = pbxProject.GetBuildPhaseName(phaseGuid);
            Debug.Log($"Name: {phaseName}");
        }
    }
}
```
