---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.html"
source_sha256: 49436953e31347789c502bbb7f0c275959fa3cb2ae1878cd07d4cc9941087192
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetUnityFrameworkTargetGuid

## Declaration

```csharp
public string GetUnityFrameworkTargetGuid();
```

### Returns

**string**
The GUID for the framework target.

### Description

Returns the GUID of the framework target in Unity project.

Returns the GUID of the framework target. This target includes source code, plugins, dependent frameworks, and source compile/link build options.
You can retrieve the other targets using [GetUnityMainTargetGuid](iOS.Xcode.PBXProject.GetUnityMainTargetGuid.md) and [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md).

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetUnityFrameworkTargetGuid  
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

        // Get the GUID for the UnityFramework target
        string unityFrameworkGuid = pbxProject.GetUnityFrameworkTargetGuid();

        // The unityFrameworkGuid can be later used to specify UnityFramework as the target when manipulating the pbxproj file
        pbxProject.AddFrameworkToProject(unityFrameworkGuid, "Security.framework", false);
        pbxProject.SetBuildProperty(unityFrameworkGuid, "ENABLE_BITCODE", "NO");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
