---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetBuildPropertyForAnyConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetBuildPropertyForAnyConfig.html"
source_sha256: b0337d82608b75822f8e80290b489c9b6d0785f0efb144b779a138a4a88ef13f
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetBuildPropertyForAnyConfig

## Declaration

```csharp
public string GetBuildPropertyForAnyConfig(IEnumerable<string> targetGuids,
string name);
```

## Declaration

```csharp
public string GetBuildPropertyForAnyConfig(string targetGuid,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| targetGuids | The GUID of the targets, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| name | The name of the build property. |

### Returns

**string**
The specified build property value.

### Description

Gets a build property value for the given name in all the build configurations for the specified target(s). If a property has multiple values, those are delimited by a space.

Values for names `LIBRARY_SEARCH_PATHS` and `FRAMEWORK_SEARCH_PATHS` are quoted if they contain spaces.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetBuildPropertyForAnyConfig  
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

        // Get the GUID for main target
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Get `Minimum iOS version` property for any configuration in main target
        string minVersion = pbxProject.GetBuildPropertyForAnyConfig(mainTargetGuid, "IPHONEOS_DEPLOYMENT_TARGET");
        Debug.Log("minVersion: " + minVersion);
    }
}
```
