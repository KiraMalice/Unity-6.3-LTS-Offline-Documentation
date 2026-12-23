---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetHeadersBuildPhaseByTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetHeadersBuildPhaseByTarget.html"
source_sha256: 296b10ed0f6cd0b166b8111f7523051e31e35ea0bd8c9d2534235ef8d991bc27
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetHeadersBuildPhaseByTarget

## Declaration

```csharp
public string GetHeadersBuildPhaseByTarget(string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |

### Returns

**string**
Returns the GUID of the existing phase or `null` if it does not exist.

### Description

Returns the GUID of the headers build phase for the given target.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetHeadersBuildPhaseByTarget  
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

        // Get the "Headers Build" build phase GUID 
        string headersBuildPhase = pbxProject.GetHeadersBuildPhaseByTarget(targetGuid);

        // Log the "Headers Build" phase GUID for debugging
        Debug.Log("'Headers Build' phase GUID: " + headersBuildPhase);
    }
}
```
