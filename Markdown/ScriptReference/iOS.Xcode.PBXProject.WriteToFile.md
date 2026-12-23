---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.WriteToFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.WriteToFile.html"
source_sha256: ebe9afad339fa4e0459ef0d5b9850f4fe957fa8e6fbec91671e420bfc8fcbaca
---

# [PBXProject](iOS.Xcode.PBXProject.md).WriteToFile

## Declaration

```csharp
public void WriteToFile(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to write the project contents to. |

### Description

Writes the project contents to the specified file.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_WriteToFile  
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

        // Get the target GUID you want to make modifications on
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Modify the project, such as adding a build propety
        pbxProject.AddBuildProperty(mainTargetGuid, "exampleProperty", "exampleValue");
        
        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
