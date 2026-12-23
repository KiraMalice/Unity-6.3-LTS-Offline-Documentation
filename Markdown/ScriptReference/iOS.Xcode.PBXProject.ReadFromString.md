---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.ReadFromString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.ReadFromString.html"
source_sha256: e538f1e085de3f6e881847b30c238c7022403025d6f75e77994f15d65d0bf561
---

# [PBXProject](iOS.Xcode.PBXProject.md).ReadFromString

## Declaration

```csharp
public void ReadFromString(string src);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The project contents. |

### Description

Reads the project from the given string.

Current contents of the project are discarded.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_ReadFromString  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {

        // Stop processing if build target is not iOS
        if (buildTarget != BuildTarget.iOS)
            return;

        // Initialize PBXProject
        string projectPath = PBXProject.GetPBXProjectPath(pathToBuiltProject);
        
        // Read the project.pbxproj file into a string
        string pbxProjectContent = File.ReadAllText(projectPath);

        // Create a PBXProject object and read from the string
        PBXProject pbxProject = new PBXProject();
        pbxProject.ReadFromString(pbxProjectContent);

        // Get the target GUID you want to make modifications on
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Modify the project, such as adding a build propety
        pbxProject.AddBuildProperty(mainTargetGuid, "exampleProperty", "exampleValue");  
        
        // Convert the modified project back to a string
        string updatedPbxProjectContent = pbxProject.WriteToString();

        // Save the updated project string back to the project.pbxproj file
        File.WriteAllText(projectPath, updatedPbxProjectContent);
    }
}
```
