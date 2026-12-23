---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetBuildPropertyForConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetBuildPropertyForConfig.html"
source_sha256: 8cdd96196cfd60ea6c89aa216d26d3f1420697a71dd817eeb285f3f79d0195e0
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetBuildPropertyForConfig

## Declaration

```csharp
public string GetBuildPropertyForConfig(string configGuid,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| configGuid | The GUID of the build configuration as returned by [BuildConfigByName](iOS.Xcode.PBXProject.BuildConfigByName.md). |
| name | The name of the build property. |

### Returns

**string**
The specified build property value.

### Description

Gets a build property value for the given name in the specified build configuration(s). If a property has multiple values they are delimited by a space.

Duplicate build properties are ignored. Values for names `LIBRARY_SEARCH_PATHS` and `FRAMEWORK_SEARCH_PATHS` are quoted if they contain spaces.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetBuildPropertyForConfig  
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

        // Get GUID for main target
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Get "Architecture" property for "Debug" configuration in main target
        string configGuid = pbxProject.BuildConfigByName(mainTargetGuid, "Debug");
        string architectures = pbxProject.GetBuildPropertyForConfig(configGuid, "ARCHS"); 
        Debug.Log("architectures: " + architectures);
    }
}
```
