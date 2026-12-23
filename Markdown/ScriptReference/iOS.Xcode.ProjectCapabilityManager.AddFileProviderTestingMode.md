---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddFileProviderTestingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddFileProviderTestingMode.html"
source_sha256: c293bafcdb979f178df075371e4cd990c691fd918636f71188d7840019ce20f5
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddFileProviderTestingMode

## Declaration

```csharp
public void AddFileProviderTestingMode();
```

### Description

Add the FileProvider Testing Mode capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddFileProviderTestingMode  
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

        // Initialize ProjectCapabilityManager and add 'FileProvider Testing Mode' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddFileProviderTestingMode();

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
