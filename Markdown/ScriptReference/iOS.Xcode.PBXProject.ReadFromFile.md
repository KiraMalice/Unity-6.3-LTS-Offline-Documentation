---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.ReadFromFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.ReadFromFile.html"
source_sha256: c7ff4aceffe8510254a46a00026c430218ba4da12e3291fb86f94ed08f48872d
---

# [PBXProject](iOS.Xcode.PBXProject.md).ReadFromFile

## Declaration

```csharp
public void ReadFromFile(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path of the file. |

### Description

Reads the project from a file identified by the given path.

Current contents of the project are discarded.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_ReadFromFile  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {

        // Stop processing if build target is not iOS
        if (buildTarget != BuildTarget.iOS)
            return;

        // Initialize PBXProject by specifying the project path
        string projectPath = PBXProject.GetPBXProjectPath(pathToBuiltProject);
        PBXProject pbxProject = new PBXProject();

        // Read project information from the project file
        pbxProject.ReadFromFile(projectPath);

        // Get target GUID you want to make modifications on
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Modify the project, such as adding a build property
        pbxProject.AddBuildProperty(mainTargetGuid, "exampleProperty", "exampleValue");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
