---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddFonts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddFonts.html"
source_sha256: 8767494e381eb5c6761af233d7dc73d4b9927804c725ebbb6ed3b6448c524a67
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddFonts

## Declaration

```csharp
public void AddFonts(iOS.Xcode.ProjectCapabilityManager.FontsOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | Mask of [FontsOptions](iOS.Xcode.ProjectCapabilityManager.FontsOptions.md) to enable. |

### Description

Add the Fonts capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddFonts  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {
        // Stop processing if build target isn't iOS

        if (buildTarget != BuildTarget.iOS)
            return;

        // Initialize PBXProject
        var projectPath = PBXProject.GetPBXProjectPath(pathToBuiltProject);
        PBXProject pbxProject = new PBXProject();
        pbxProject.ReadFromFile(projectPath);

        // Get Main target GUID
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Check if there's already an entitlements file created and use it. If not, create a new file called Example.entitlements
        string entitlementsFile = pbxProject.GetBuildPropertyForAnyConfig(mainTargetGuid, "CODE_SIGN_ENTITLEMENTS");
        if (entitlementsFile == null)
        {
            entitlementsFile = string.Format("Example.entitlements");
        }

        // Initialize ProjectCapabilityManager and add 'Fonts' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddFonts(ProjectCapabilityManager.FontsOptions.None);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
