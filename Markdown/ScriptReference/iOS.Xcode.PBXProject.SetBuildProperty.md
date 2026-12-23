---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.SetBuildProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.SetBuildProperty.html"
source_sha256: ac41ce97d97ae27646b37fdbb2dc0b0f03e94ee353bab728d2d20e2383a1687c
---

# [PBXProject](iOS.Xcode.PBXProject.md).SetBuildProperty

## Declaration

```csharp
public void SetBuildProperty(string targetGuid,
string name,
string value);
```

## Declaration

```csharp
public void SetBuildProperty(IEnumerable<string> targetGuids,
string name,
string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [GetUnityFrameworkTargetGuid](iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.md). |
| targetGuids | The GUIDs of the targets, such as the one returned by [GetUnityFrameworkTargetGuid](iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.md). |
| name | The name of the build property. For more information on build properties, refer to [Build settings reference (Apple Developer)](https://developer.apple.com/documentation/xcode/build-settings-reference). |
| value | The value of the build property. |

### Description

Sets a build property to the given value in all build configurations for the specified target(s).

Values for names `LIBRARY_SEARCH_PATHS` and `FRAMEWORK_SEARCH_PATHS` are quoted if they contain spaces.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_SetBuildProperty  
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

        // Get the GUID that you want to set a build property on
        string unityFrameworkTargetGuid = pbxProject.GetUnityFrameworkTargetGuid();

        // Set "ENABLE_BITCODE" to "NO" for UnityFramework target
        pbxProject.SetBuildProperty(unityFrameworkTargetGuid, "ENABLE_BITCODE", "NO");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
