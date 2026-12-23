---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetUnityMainTargetGuid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetUnityMainTargetGuid.html"
source_sha256: 568da117e2da4e41d95374bfda9ac0ad0fd9bd3f27ccc8c08a0749ebc511f754
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetUnityMainTargetGuid

## Declaration

```csharp
public string GetUnityMainTargetGuid();
```

### Returns

**string**
The GUID for the main target.

### Description

Returns the GUID of the main target in Unity project.

Returns the GUID of the main target. This target includes everything except source code, plugins, dependent frameworks, and source compile and link build options. To retreive the full framework, use [GetUnityFrameworkTargetGuid](iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.md).

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetUnityMainTargetGuid  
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

        // Get the GUID for the main target
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // The mainTargetGuid can be later used to specify where to apply changes when manipulating the pbxproj file
        pbxProject.AddFrameworkToProject(mainTargetGuid, "Security.framework", false);
        pbxProject.SetBuildProperty(mainTargetGuid, "ENABLE_BITCODE", "NO");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }

}
```
