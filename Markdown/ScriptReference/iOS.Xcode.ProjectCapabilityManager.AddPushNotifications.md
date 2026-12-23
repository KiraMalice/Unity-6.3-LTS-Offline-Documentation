---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddPushNotifications.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddPushNotifications.html"
source_sha256: 8c179ccb7834fcf29ce83c08adeffcfd57e2fda6488a9be243613a59b53d9d60
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddPushNotifications

## Declaration

```csharp
public void AddPushNotifications(bool development);
```

### Parameters

| Parameter | Description |
| --- | --- |
| development | Enable or disable development mode. Development mode should be used while testing your application outside of the App Store. |

### Description

Add the Apple Push Notifications capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddPushNotifications  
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

        // Initialize ProjectCapabilityManager and add 'Push Notifications' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddPushNotifications(true);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
