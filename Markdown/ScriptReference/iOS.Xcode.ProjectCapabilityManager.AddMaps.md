---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddMaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddMaps.html"
source_sha256: 22ccd2184c046fb9ef7a5ef0af76444d35d0926e039b426b2f2d5c2d5db00d36
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddMaps

## Declaration

```csharp
public void AddMaps(iOS.Xcode.MapsOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | Mask of [MapsOptions](iOS.Xcode.MapsOptions.md) to enable. |

### Description

Add the Maps capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddMaps  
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

        // Initialize ProjectCapabilityManager and add 'Maps' capability
        // Add additional MapsOptions as required
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddMaps(MapsOptions.Car | MapsOptions.Bike);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
