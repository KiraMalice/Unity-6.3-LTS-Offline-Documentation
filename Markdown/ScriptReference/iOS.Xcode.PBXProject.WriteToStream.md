---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.WriteToStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.WriteToStream.html"
source_sha256: a9c82bbe731ded66f83bcf7ee22583b6ad026ec606ed7e13ee03e06bd993ba31
---

# [PBXProject](iOS.Xcode.PBXProject.md).WriteToStream

## Declaration

```csharp
public void WriteToStream(TextWriter sw);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sw | Text writer to write to. |

### Description

Writes the project contents to the specified text writer.

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_WriteToStream  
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

        // Initialize PBXProject by reading project info from stream
        using (StreamReader sr = new StreamReader(projectPath))
        {
            pbxProject.ReadFromStream(sr);
        }
        
        // Get target GUID you want to make modifications on
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Modify the project, such as adding a build property
        pbxProject.AddBuildProperty(mainTargetGuid, "exampleProperty", "exampleValue");           

        // Apply changes to the pbxproj file using WriteToStream
        using (StreamWriter sw = new StreamWriter(projectPath))
        {
            pbxProject.WriteToStream(sw);
        }
    }
}
```
