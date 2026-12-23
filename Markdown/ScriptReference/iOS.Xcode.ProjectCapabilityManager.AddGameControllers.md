---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddGameControllers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddGameControllers.html"
source_sha256: 3b5d07077108bc3fec7361748ffebfd328105db378ca6947c17d2c5474ca1dc1
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddGameControllers

## Declaration

```csharp
public void AddGameControllers(iOS.Xcode.ProjectCapabilityManager.GameControllersOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | Mask of [GameControllersOptions](iOS.Xcode.ProjectCapabilityManager.GameControllersOptions.md) to enable. |

### Description

Add the Game Controllers capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddGameControllers  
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

        // Initialize ProjectCapabilityManager and add 'Game Controllers' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddGameControllers(ProjectCapabilityManager.GameControllersOptions.ExtendedGamepad | ProjectCapabilityManager.GameControllersOptions.MicroGamepad);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
