---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddMatterAllowSetupPayload.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddMatterAllowSetupPayload.html"
source_sha256: e8f1746630f3d10e383e2392040c3c2dcb9cba1d0bc6bb05203061894493afb3
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddMatterAllowSetupPayload

## Declaration

```csharp
public void AddMatterAllowSetupPayload();
```

### Description

Add the Matter Allow Setup Payload capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddMatterAllowSetupPayload  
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

        // Initialize ProjectCapabilityManager and add 'Matter Allow Setup Payload' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddMatterAllowSetupPayload();

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
