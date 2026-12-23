---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.TargetGuidByName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.TargetGuidByName.html"
source_sha256: e4efb55b4690a092175c27176b2969aa2642ae718aaa78dddf7fde5d9c75b92d
---

# [PBXProject](iOS.Xcode.PBXProject.md).TargetGuidByName

## Declaration

```csharp
public string TargetGuidByName(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the native target. |

### Returns

**string**
The GUID identifying the native target.

### Description

Returns the GUID of the native target with the given name.

**Note**: To retrieve a GUID for a Unity generated target, use [GetUnityMainTargetGuid](iOS.Xcode.PBXProject.GetUnityMainTargetGuid.md) or [GetUnityFrameworkTargetGuid](iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.md)

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_TargetGuidByName  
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

        // Get GUID for the UnityFramework using it's name 
        string unityFrameworkGuid = pbxProject.TargetGuidByName("UnityFramework");

        // The unityFrameworkGuid can be later used to specify UnityFramework as the target when manipulating the pbxproj file
        pbxProject.AddFrameworkToProject(unityFrameworkGuid, "Security.framework", false);
        pbxProject.SetBuildProperty(unityFrameworkGuid, "ENABLE_BITCODE", "NO");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
