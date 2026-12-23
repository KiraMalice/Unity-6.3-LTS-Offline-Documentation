---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddAppAttest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddAppAttest.html"
source_sha256: fe7ff45b33ebf62091bf089c029ac69363e8982f025f6e88b776c226eff426b8
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddAppAttest

## Declaration

```csharp
public void AddAppAttest(iOS.Xcode.ProjectCapabilityManager.AppAttestOptions option);
```

### Parameters

| Parameter | Description |
| --- | --- |
| option | The App Attest option to configure. |

### Description

Add the App Attest capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddAppAttest  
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

        // Get ther Main target GUID
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Check if there's already an entitlements file created and use it. If not, create a new file called Example.entitlements
        string entitlementsFile = pbxProject.GetBuildPropertyForAnyConfig(mainTargetGuid, "CODE_SIGN_ENTITLEMENTS");
        if (entitlementsFile == null)
        {
            entitlementsFile = string.Format("Example.entitlements");
        }

        // Initialize ProjectCapabilityManager and add 'App Attest' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddAppAttest(ProjectCapabilityManager.AppAttestOptions.Development);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
