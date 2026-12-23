---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.RemoveBuildConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.RemoveBuildConfig.html"
source_sha256: be5c806271b7794793398f6b9040db0eafa02c1ef16994eb9b34987f2be306fc
---

# [PBXProject](iOS.Xcode.PBXProject.md).RemoveBuildConfig

## Declaration

```csharp
public void RemoveBuildConfig(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the build configuration. |

### Description

Removes all build configurations with the given name from all targets in the project.

The number and names of the build configurations is a project-wide setting. Each target has the same number of build configurations and the names of these build configurations is the same. The function does nothing if the build configuration with the specified name does not exist.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_RemoveBuildConfig  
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

        // Remove the configuration name from all targets
        // This can be any custom configuration as well as default Unity configurations such as "Debug", "Release", etc.
        pbxProject.RemoveBuildConfig("ConfigName");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
