---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.ProjectGuid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.ProjectGuid.html"
source_sha256: 1ad6d790a90ab5b0ae01943a8397eef9d1f9bdebff5af08458b90d4a761dca8b
---

# [PBXProject](iOS.Xcode.PBXProject.md).ProjectGuid

## Declaration

```csharp
public string ProjectGuid();
```

### Returns

**string**
The GUID of the project.

### Description

Returns the GUID of the project.

The project GUID identifies a project-wide native target which is used to set project-wide properties. This GUID can be passed to any functions that accepts target GUIDs as parameters.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_ProjectGuid  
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

        // Get the project GUID
        string projectGuid = pbxProject.ProjectGuid();

        // Log the project GUID for debugging
        Debug.Log("Project GUID: " + projectGuid);
        
        // Use the GUID to make project-wide changes such as adding properties
        pbxProject.AddBuildProperty(projectGuid, "exampleProperty", "exampleValue");

        // Apply changes to the pbxproj file if there were any
        pbxProject.WriteToFile(projectPath);
    }
}
```
