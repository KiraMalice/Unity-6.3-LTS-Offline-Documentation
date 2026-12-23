---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.ContainsFramework.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.ContainsFramework.html"
source_sha256: 753f76350cc6e623969efb2f003f496344da375f61ff789a94b75ac4e6106fc4
---

# [PBXProject](iOS.Xcode.PBXProject.md).ContainsFramework

## Declaration

```csharp
public bool ContainsFramework(string targetGuid,
string framework);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| framework | The name of the framework. The extension of the filename must be `.framework`. |

### Returns

**bool**
Returns true if the given framework is a dependency of the given target.

### Description

Checks whether the given system framework is a dependency of a target.

The function assumes system frameworks are located in `System/Library/Frameworks` in the SDK source tree.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_ContainsFramework  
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

        // Get GUID for Main target
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Check if the target contains the specified framework as a dependency
        string frameworkName = "ExampleFramework.framework";
        if (pbxProject.ContainsFramework(mainTargetGuid, frameworkName))
        {
            Debug.Log("Framework " + frameworkName + " was found.");
            // Continue your logic
        }
        else
        {
            Debug.Log("Framework " + frameworkName + " was not found.");
        }

        // If any changes were made to the PBXProject instance, apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```
