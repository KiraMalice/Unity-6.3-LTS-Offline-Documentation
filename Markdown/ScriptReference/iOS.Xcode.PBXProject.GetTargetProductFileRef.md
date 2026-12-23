---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetTargetProductFileRef.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetTargetProductFileRef.html"
source_sha256: c38b52bdfb74b0fd9eaf105ece4b8425639016b85fc16bd7d4a275fd8d9c0868
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetTargetProductFileRef

## Declaration

```csharp
public string GetTargetProductFileRef(string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |

### Returns

**string**
The file reference of the artifact created by building target.

### Description

Returns the file reference of the artifact created by building target.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetTargetProductFileRef  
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
        string targetGuid = pbxProject.GetUnityMainTargetGuid();

        // Get the "Product File Ref" GUID 
        string productFileRef = pbxProject.GetTargetProductFileRef(targetGuid);

        // Log the "Product File Ref" GUID for debugging
        Debug.Log("'Product File Ref' GUID: " + productFileRef);
    }
}
```
