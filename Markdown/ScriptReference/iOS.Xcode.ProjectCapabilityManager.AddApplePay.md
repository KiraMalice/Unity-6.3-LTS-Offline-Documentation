---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddApplePay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddApplePay.html"
source_sha256: 5d83a9d875d10794f907b399016a8c945afd600d2e8a61d933e47ce8f7276e76
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddApplePay

## Declaration

```csharp
public void AddApplePay(string[] merchants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| merchants | Array of merchant IDs. |

### Description

Add the Apple Pay capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddApplePay  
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

        // Add 'Apple Pay' capability and pass any merchant IDs you want to use as a string array
        string[] merchants = new string[] { "exampleMerchant1", "exampleMerchant2" };
        capabilityManager.AddApplePay(merchants);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
