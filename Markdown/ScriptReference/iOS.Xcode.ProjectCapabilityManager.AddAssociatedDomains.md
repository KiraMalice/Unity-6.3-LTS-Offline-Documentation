---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddAssociatedDomains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddAssociatedDomains.html"
source_sha256: 39175e4c1401722fc2487e97d05e9383e53f4ae7e144efab30fd3b5d5d21987c
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddAssociatedDomains

## Declaration

```csharp
public void AddAssociatedDomains(string[] domains);
```

### Parameters

| Parameter | Description |
| --- | --- |
| domains | A list of domains to create a secure associtaion. |

### Description

Add the Associated Domains capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddAssociatedDomains  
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

        // Add 'Associated Domains' capability and pass the chosen domains as a string array
        string[] domains = new string[] { "example.domain.one", "example.domain.two" };
        capabilityManager.AddAssociatedDomains(domains);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
