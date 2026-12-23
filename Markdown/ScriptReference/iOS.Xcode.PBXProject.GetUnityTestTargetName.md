---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetUnityTestTargetName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetUnityTestTargetName.html"
source_sha256: ae0562b0919ff9e6dc27a69f8c2e864f3c4ea8889c6d2b80747f5cb8f443b2d6
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetUnityTestTargetName

## Declaration

```csharp
public static string GetUnityTestTargetName();
```

### Returns

**string**
The default test target name.

### Description

Returns the default test target name.

Use the returned target name to retrieve the GUID of the target via [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md).   
  
**Note**: This function can only be used in Unity-generated projects.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetUnityTestTargetName  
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

        // Get the Test target name
        string testTargetName = PBXProject.GetUnityTestTargetName();

        // Use the name to get Test target GUID
        string testTargetGuid = pbxProject.TargetGuidByName(testTargetName);

        // The test target GUID can be later used manipulating the pbxproj file
        pbxProject.AddFrameworkToProject(testTargetGuid, "Security.framework", false);
        pbxProject.SetBuildProperty(testTargetGuid, "ENABLE_BITCODE", "NO");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
