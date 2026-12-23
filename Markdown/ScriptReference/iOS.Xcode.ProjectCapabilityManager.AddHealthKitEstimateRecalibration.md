---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddHealthKitEstimateRecalibration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddHealthKitEstimateRecalibration.html"
source_sha256: 54712dc093ad3286abaeb775ee5dd2650e844ab9b552bb65440c84c9f554b7fc
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddHealthKitEstimateRecalibration

## Declaration

```csharp
public void AddHealthKitEstimateRecalibration();
```

### Description

Add the HealthKit Estimate Recalibration capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddHealthKitEstimateRecalibration  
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

        // Initialize ProjectCapabilityManager and add 'HealthKit Estimate Recalibration' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddHealthKitEstimateRecalibration();

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
