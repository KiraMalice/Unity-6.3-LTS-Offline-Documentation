---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetEntitlementFilePathForTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetEntitlementFilePathForTarget.html"
source_sha256: d9be595c8647371222b6843774da789220bf13a3a873eaca58c183f505f4e7bc
---

# [PBXProject](iOS.Xcode.PBXProject.md).GetEntitlementFilePathForTarget

## Declaration

```csharp
public string GetEntitlementFilePathForTarget(string targetGuid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |

### Returns

**string**
The relative path to the entitlement file or `null` if it does not exist.

### Description

Returns the relative path to the entitlement file for the specified build target.

```csharp
using UnityEngine;
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_GetEntitlementFilePathForTarget  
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

        // Get the entitlements file path 
        string entitlementPath = pbxProject.GetEntitlementFilePathForTarget(targetGuid);

        // Log the Entitlement file path to console for debugging
        Debug.Log("Entitlement file path: " + entitlementPath);
    }
}
```
