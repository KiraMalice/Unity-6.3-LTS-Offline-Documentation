---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.RemoveFrameworkFromProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.RemoveFrameworkFromProject.html"
source_sha256: a08cf06e6421a793894273ae54f43829968fe6d71c51b7b23ea06af07852d118
---

# [PBXProject](iOS.Xcode.PBXProject.md).RemoveFrameworkFromProject

## Declaration

```csharp
public void RemoveFrameworkFromProject(string targetGuid,
string framework);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| framework | The name of the framework. The extension of the filename must be `.framework`. |

### Description

Removes a system framework dependency for the specified target.

The function assumes system frameworks are located in the `System/Library/Frameworks` folder in the SDK source tree.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_RemoveFrameworkFromProject  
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

        // Get the target GUID
        string unityFrameworkTargetGuid = pbxProject.GetUnityFrameworkTargetGuid();

        // Remove a framework from UnityFramework target
        pbxProject.RemoveFrameworkFromProject(unityFrameworkTargetGuid, "CoreMedia.framework");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
