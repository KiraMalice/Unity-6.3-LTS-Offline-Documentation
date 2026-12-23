---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.FindFileGuidByRealPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.FindFileGuidByRealPath.html"
source_sha256: 3fb0fa6e028c30d3f89bc7e334575d01a711b12ad50b522b7e2681edfa78fc34
---

# [PBXProject](iOS.Xcode.PBXProject.md).FindFileGuidByRealPath

## Declaration

```csharp
public string FindFileGuidByRealPath(string path,
iOS.Xcode.PBXSourceTree sourceTree);
```

## Declaration

```csharp
public string FindFileGuidByRealPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The physical path of the file. |
| sourceTree | The source tree path is relative to. The [PBXSourceTree.Group](iOS.Xcode.PBXSourceTree.Group.md) tree is not supported. |

### Returns

**string**
The GUID of the file if the search succeeded. Returns null if not successful.

### Description

Finds a file with the given physical path in the project.

The version without source tree argument matches paths of all known files. Use this overload with care.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_FindFileGuidByRealPath  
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

        // Get the GUID by using it's real path and print it to the Console
        string filePath = "Path/To/ExampleFile.txt";
        string fileGuid = pbxProject.FindFileGuidByRealPath(filePath);
        Debug.Log("File GUID: " + fileGuid);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
