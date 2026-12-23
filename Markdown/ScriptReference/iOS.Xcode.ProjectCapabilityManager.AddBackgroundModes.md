---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddBackgroundModes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddBackgroundModes.html"
source_sha256: b0336f7e3ee055a2ce9d27b57be4e0a15ac6df2034a17dd55cb00d1082542bca
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddBackgroundModes

## Declaration

```csharp
public void AddBackgroundModes(iOS.Xcode.BackgroundModesOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | Mask of [BackgroundModesOptions](iOS.Xcode.BackgroundModesOptions.md) to enable. |

### Description

Add the Background Modes capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddBackgroundModes  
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

        // Initialize ProjectCapabilityManager
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);

        // Add 'Background Modes' capability and pass any BackgroundModes you want to enable
        capabilityManager.AddBackgroundModes(BackgroundModesOptions.BackgroundFetch | BackgroundModesOptions.LocationUpdates);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
