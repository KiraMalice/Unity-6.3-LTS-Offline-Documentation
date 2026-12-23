---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddWallet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddWallet.html"
source_sha256: 51344b012157f80035473e7ff0ce3b59adac956bc97295f0a2a232c1b93932b5
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddWallet

## Declaration

```csharp
public void AddWallet(string[] passSubset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| passSubset | Array of pass subsets to enable. For more information, refer to [Configure Wallet](https://help.apple.com/xcode/mac/current/#/devfc3f493bb) |

### Description

Add the Wallet capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddWallet  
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

        // Add 'Wallet' capability and pass any required pass subsets as a string array
        string[] passSubsets = new string[] { "examplePass1", "examplePass2" };
        capabilityManager.AddWallet(passSubsets);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
