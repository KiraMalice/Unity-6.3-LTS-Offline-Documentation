---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddClassKit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddClassKit.html"
source_sha256: d582e1a22348b3accf33bab18a9bbb7c9edb9241d2da24bd0ccf093e5622aff7
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddClassKit

## Declaration

```csharp
public void AddClassKit(iOS.Xcode.ProjectCapabilityManager.ClassKitOptions option);
```

### Parameters

| Parameter | Description |
| --- | --- |
| option | The ClassKit option to configure. |

### Description

Add the ClassKit capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddClassKit  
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

        // Initialize ProjectCapabilityManager and add 'Class Kit' capability
        ProjectCapabilityManager capabilityManager = new ProjectCapabilityManager(projectPath, entitlementsFile, targetGuid: mainTargetGuid);
        capabilityManager.AddClassKit(ProjectCapabilityManager.ClassKitOptions.Development);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
