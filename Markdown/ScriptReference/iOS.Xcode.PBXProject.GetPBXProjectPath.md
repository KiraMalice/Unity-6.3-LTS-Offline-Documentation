---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetPBXProjectPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetPBXProjectPath.html"
source_sha256: 60895fd0a8d08e93277f263dff8bd03e95dc9bdd3dc55b2e778331f4b6a2e50b
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetPBXProjectPath

## Declaration

```csharp
public static string GetPBXProjectPath(string buildPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildPath | The project build path. |

### Returns

**string**
The path to the PBX project file. This path can be opened later using the [ReadFromFile](iOS.Xcode.PBXProject.ReadFromFile.md) function.

### Description

Returns the path to PBX project in the given Unity build path.

This function can only be used for Unity-generated projects.  
  
**Note:** On VisionOS and macOS platforms this will return `BUILDPATH/Unity-iPhone.xcodeproj/project.pbxproj`, which isn't correct. Its not recommended to use this method when developing for visionOS or macOS.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetPBXProjectPath  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {

        // Stop processing if build target is not iOS
        if (buildTarget != BuildTarget.iOS)
            return;

        // Initialize PBXProject by using GetPBXProjectPath to create PBXProject object
        string projectPath = PBXProject.GetPBXProjectPath(pathToBuiltProject);
        PBXProject pbxProject = new PBXProject();
        pbxProject.ReadFromFile(projectPath);

        // Get the GUID for the UnityFramework using it's name 
        string unityFrameworkGuid = pbxProject.TargetGuidByName("UnityFramework");

        // The unityFrameworkGuid can be used later to specify the UnityFramework as the target when manipulating the pbxproj file
        pbxProject.AddFrameworkToProject(unityFrameworkGuid, "Security.framework", false);
        pbxProject.SetBuildProperty(unityFrameworkGuid, "ENABLE_BITCODE", "NO");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
