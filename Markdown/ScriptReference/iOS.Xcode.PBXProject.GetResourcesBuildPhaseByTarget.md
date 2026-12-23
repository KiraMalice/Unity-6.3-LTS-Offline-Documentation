---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetResourcesBuildPhaseByTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetResourcesBuildPhaseByTarget.html"
source_sha256: f6948668db7cd8226f8e5365c61e5a0e9ebddefe3b06b8f5fa82d703b1978fe8
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetResourcesBuildPhaseByTarget

## Declaration

```csharp
public string GetResourcesBuildPhaseByTarget(string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |

### Returns

**string**
Returns the GUID of the existing phase or `null` if it does not exist.

### Description

Returns the GUID of resources build phase for the given target.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetResourcesBuildPhaseByTarget  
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

        // Get the "Resources Build" build phase GUID 
        string resourcesBuildPhase = pbxProject.GetResourcesBuildPhaseByTarget(targetGuid);

        // Log the "Resources Build" phase GUID for debugging
        Debug.Log("'Resources Build' phase GUID: " + resourcesBuildPhase);
    }
}
```
