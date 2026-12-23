---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetSourcesBuildPhaseByTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetSourcesBuildPhaseByTarget.html"
source_sha256: 0da8729f989f5adeee57240a52ce7d0951d38a93ba810f658996af377b6d7aee
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetSourcesBuildPhaseByTarget

## Declaration

```csharp
public string GetSourcesBuildPhaseByTarget(string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |

### Returns

**string**
Returns the GUID of the existing phase or `null` if it does not exist.

### Description

Returns the GUID of sources build phase for the given target.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetSourcesBuildPhaseByTarget  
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
        string targetGuid = pbxProject.GetUnityMainTargetGuid();

        // Get the "Sources Build" build phase GUID 
        string sourcesBuildPhase = pbxProject.GetSourcesBuildPhaseByTarget(targetGuid);

        // Log the "Sources Build" phase GUID for debugging
        Debug.Log("'Sources Build' phase GUID: " + sourcesBuildPhase);
    }
}
```
