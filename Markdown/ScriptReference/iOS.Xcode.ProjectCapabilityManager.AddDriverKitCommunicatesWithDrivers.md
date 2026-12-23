---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddDriverKitCommunicatesWithDrivers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddDriverKitCommunicatesWithDrivers.html"
source_sha256: b1a4c9cb51755ccb7e2999058b8cb50299dce5c29473712526c114e4c2d23a03
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddDriverKitCommunicatesWithDrivers

## Declaration

```csharp
public void AddDriverKitCommunicatesWithDrivers();
```

### Description

Add the DriverKit Communicates with Drivers capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddDriverKitCommunicatesWithDrivers  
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

        // Initialize ProjectCapabilityManager and add 'DriverKit Communicates With Drivers' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddDriverKitCommunicatesWithDrivers();

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
