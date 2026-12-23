---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddAppGroups.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddAppGroups.html"
source_sha256: c2517c41af18b78efcf29a86b58d5edb50c6da1a8187233428b26f411e36aaf6
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddAppGroups

## Declaration

```csharp
public void AddAppGroups(string[] groups);
```

### Parameters

| Parameter | Description |
| --- | --- |
| groups | Array of group names. |

### Description

Add the App Groups capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddAppGroups  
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

        // Add 'App Groups' capability and pass any group IDs to use as a string array
        string[] groups = new string[] { "exampleGroup1", "exampleGroup2" };
        capabilityManager.AddAppGroups(groups);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
