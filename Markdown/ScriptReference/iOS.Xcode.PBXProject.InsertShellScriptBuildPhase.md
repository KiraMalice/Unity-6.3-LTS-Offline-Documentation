---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.InsertShellScriptBuildPhase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.InsertShellScriptBuildPhase.html"
source_sha256: 36e40a99f61e166b695ed7eccbd8677f6f622ea914c524ef24749c7e0974bd2d
---

# [PBXProject](iOS.Xcode.PBXProject.md).InsertShellScriptBuildPhase

## Declaration

```csharp
public string InsertShellScriptBuildPhase(int index,
string targetGuid,
string name,
string shellPath,
string shellScript);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The position at which to insert the new build phase. If it's higher than the total number of build phases, the new phase is added at the end. |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| name | The name of the phase. |
| shellPath | The shell path. |
| shellScript | The shell script. |

### Returns

**string**
Returns the GUID of the new phase.

### Description

Creates a new shell script build phase for a given target.

The build phase is inserted at the specified position. You can query all the defined build phases using [GetAllBuildPhasesForTarget](iOS.Xcode.PBXProject.GetAllBuildPhasesForTarget.md).

```csharp
using UnityEditor;
using System.IO;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_InsertShellScriptBuildPhase  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {

        // Stop processing if build target is not iOS
        if (buildTarget != BuildTarget.iOS)
            return;

        // Initialize PBXProject
        string projectPath = PBXProject.GetPBXProjectPath(pathToBuiltProject);
        PBXProject pbxProject = new PBXProject();
        pbxProject.ReadFromFile(projectPath);

        // Get GUID of the target you want to add the Shell Script Phase to
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Add the Shell Script Phase to that target as first custom Shell Script phase (index 0)
        pbxProject.InsertShellScriptBuildPhase(0, mainTargetGuid, "exampleScript1", "", "echo exampleCommand1");

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }
}
```

---

## Declaration

```csharp
public string InsertShellScriptBuildPhase(int index,
string targetGuid,
string name,
string shellPath,
string shellScript,
List<string> inputPaths);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The position at which to insert the new build phase. If it's higher than the total number of build phases, the new phase is added at the end. |
| targetGuid | The GUID of the target, such as the one returned by [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md). |
| name | The name of the phase. |
| shellPath | The shell path. |
| shellScript | The shell script. |
| inputPaths | The shell script input dependencies. |

### Returns

**string**
Returns the GUID of the new phase.

### Description

Creates a new shell script build phase for a given target.

The build phase is inserted at the specified position. You can query all the defined build phases using [GetAllBuildPhasesForTarget](iOS.Xcode.PBXProject.GetAllBuildPhasesForTarget.md).
