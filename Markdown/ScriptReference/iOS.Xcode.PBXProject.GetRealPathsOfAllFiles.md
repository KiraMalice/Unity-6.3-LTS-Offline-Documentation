---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetRealPathsOfAllFiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetRealPathsOfAllFiles.html"
source_sha256: 809b3c8370fdcae7fe1438137636933e59a414e30fcf8538604801b54362ec72
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetRealPathsOfAllFiles

## Declaration

```csharp
public IReadOnlyList<string> GetRealPathsOfAllFiles(iOS.Xcode.PBXSourceTree sourceTree);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceTree | The source tree the path is relative to. The default source tree is [PBXSourceTree.Source](iOS.Xcode.PBXSourceTree.Source.md). This does not support the [PBXSourceTree.Group](iOS.Xcode.PBXSourceTree.Group.md). |

### Returns

**IReadOnlyList<string>**
Returns paths of all project files that use relative location.

### Description

Return a list of all known files.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;
using System.Linq;

public class Sample_GetRealPathsOfAllFiles  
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

        // Get real paths of all project files that use relative location
        string[] filePaths = pbxProject.GetRealPathsOfAllFiles(PBXSourceTree.Source).ToArray();
        
        // Print all paths to console for debugging
        foreach (string path in filePaths)
        {
            Debug.Log(path);
        }
    }
}
```
