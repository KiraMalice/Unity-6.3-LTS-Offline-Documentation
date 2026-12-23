---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddNetworkExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddNetworkExtensions.html"
source_sha256: dba4fabc0f5f87c8cf398334eddd70b553298c243271508d18243323f85d1811
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddNetworkExtensions

## Declaration

```csharp
public void AddNetworkExtensions(iOS.Xcode.ProjectCapabilityManager.NetworkExtensionsOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | Mask of [NetworkExtensionsOptions](iOS.Xcode.ProjectCapabilityManager.NetworkExtensionsOptions.md) to enable. |

### Description

Add the Network Extensions capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddNetworkExtensions  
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

        // Initialize ProjectCapabilityManager and add 'Network Extensions' capability
        // Add additional NetworkExtensionsOptions as required
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddNetworkExtensions(ProjectCapabilityManager.NetworkExtensionsOptions.AppProxy | ProjectCapabilityManager.NetworkExtensionsOptions.ContentFilter);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
