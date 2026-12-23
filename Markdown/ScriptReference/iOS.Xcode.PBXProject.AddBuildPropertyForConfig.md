---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.AddBuildPropertyForConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.AddBuildPropertyForConfig.html"
source_sha256: c66580f4db4427c329b4a996ca0abdcd0312e203ac5425e340f639a547f7e2c4
---

# [PBXProject](iOS.Xcode.PBXProject.md).AddBuildPropertyForConfig

## Declaration

```csharp
public void AddBuildPropertyForConfig(string configGuid,
string name,
string value);
```

## Declaration

```csharp
public void AddBuildPropertyForConfig(IEnumerable<string> configGuids,
string name,
string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| configGuid | The GUID of the build configuration as returned by [BuildConfigByName](iOS.Xcode.PBXProject.BuildConfigByName.md). |
| configGuids | An array of GUIDs of build configurations. |
| name | The name of the build property. |
| value | The value of the build property. |

### Description

Adds a value to build property list of the given build configuration(s).

Duplicate build properties are ignored. Values for names `LIBRARY_SEARCH_PATHS` and `FRAMEWORK_SEARCH_PATHS` are quoted if they contain spaces.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.iOS.Xcode;
using UnityEditor.Callbacks;
using System.IO;

public class Sample_AddBuildPropertyForConfig  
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

        // Get GUID for Main target  
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Add the Build Config with a given name
        string configName = "exampleConfig";
        pbxProject.AddBuildConfig(configName);

        // Get the GUID for the newly created config
        string configGuid = pbxProject.BuildConfigByName(mainTargetGuid, configName);

        // Add a Build Property to the "exampleConfig"
        pbxProject.AddBuildPropertyForConfig(configGuid, "exampleProperty", "exampleValue");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
