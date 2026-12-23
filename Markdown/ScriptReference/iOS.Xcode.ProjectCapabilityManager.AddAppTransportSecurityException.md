---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddAppTransportSecurityException.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AddAppTransportSecurityException.html"
source_sha256: aad7f7f447964db644dbbac3f10a274190eb33b1e9de8e5475775d6f54d28af0
---

# [ProjectCapabilityManager](iOS.Xcode.ProjectCapabilityManager.md).AddAppTransportSecurityException

## Declaration

```csharp
public void AddAppTransportSecurityException(AppTransportSecurityExceptionEntry[] entries,
bool overwrite);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entries | The list of App Transport Security Exception entries to configure. |
| overwrite | Set to true to overwrite existing data. The default value is false. |

### Description

Add the App Transport Security Exception capability.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddAppTransportSecurityException  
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
        
        // Set up App Transport Security Exception domain array
        ProjectCapabilityManager.AppTransportSecurityExceptionEntry[] entries = new ProjectCapabilityManager.AppTransportSecurityExceptionEntry[]{
            new ProjectCapabilityManager.AppTransportSecurityExceptionEntry("exampledomain.com", true, true, "20.1", true),
            new ProjectCapabilityManager.AppTransportSecurityExceptionEntry("secondexampledomain.com", true, true, "20.3", false),
            new ProjectCapabilityManager.AppTransportSecurityExceptionEntry("thirdexampledomain.com", true, true, "20.4", false)
        };

        // Add 'App Transport Security Exception' capability and pass previously created domain array
        capabilityManager.AddAppTransportSecurityException(entries);

        // Call WriteToFile to save the changes to project file
        capabilityManager.WriteToFile();
    }

}
```
