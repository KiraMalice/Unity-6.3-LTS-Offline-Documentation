---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.SetBuildPropertyForConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.SetBuildPropertyForConfig.html"
source_sha256: 81c3fa99eecd8dfade93e2ac0f5ce57cc6ff2b154fd01fd53aefa318e5a9502d
---

# [PBXProject](iOS.Xcode.PBXProject.md).SetBuildPropertyForConfig

## Declaration

```csharp
public void SetBuildPropertyForConfig(string configGuid,
string name,
string value);
```

## Declaration

```csharp
public void SetBuildPropertyForConfig(IEnumerable<string> configGuids,
string name,
string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| configGuid | The GUID of the build configuration as returned by [BuildConfigByName](iOS.Xcode.PBXProject.BuildConfigByName.md). |
| configGuids | The GUIDs of the build configurations as returned by [BuildConfigByName](iOS.Xcode.PBXProject.BuildConfigByName.md). |
| name | The name of the build property. |
| value | The value of the build property. |

### Description

Sets a build property to the given value in the specified build configuration(s).

Duplicate build properties are ignored. Values for names `LIBRARY_SEARCH_PATHS` and `FRAMEWORK_SEARCH_PATHS` are quoted if they contain spaces.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_SetBuildPropertyForConfig  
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

        // Get the GUID you want to set a build property on
        string unityFrameworkTargetGuid = pbxProject.GetUnityFrameworkTargetGuid();

        // Get the GUID of the "Debug" config so you can use it to change config-specific settings
        string configGuid = pbxProject.BuildConfigByName(unityFrameworkTargetGuid, "Debug");

        // Set "ENABLE_BITCODE" to "NO" for "Debug" config 
        pbxProject.SetBuildPropertyForConfig(configGuid, "ENABLE_BITCODE", "NO");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
