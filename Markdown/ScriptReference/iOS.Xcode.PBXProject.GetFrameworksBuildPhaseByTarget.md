---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetFrameworksBuildPhaseByTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetFrameworksBuildPhaseByTarget.html"
source_sha256: b5bb4cca289f5866bc14900ae4db47edcda0fb23da403c5397c9e3550aedba14
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetFrameworksBuildPhaseByTarget

## Declaration

```csharp
public string GetFrameworksBuildPhaseByTarget(string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |

### Returns

**string**
Returns the GUID of the existing phase or `null` if it does not exist.

### Description

Returns the GUID of frameworks build phase for the given target.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetFrameworksBuildPhaseByTarget  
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

        // Get the "Frameworks Build" build phase GUID 
        string frameworkBuildPhase = pbxProject.GetFrameworksBuildPhaseByTarget(targetGuid);

        // Log the "Embed Frameworks" build phase GUID for debugging
        Debug.Log("'Frameworks Build' phase GUID: " + frameworkBuildPhase);
    }
}
```
