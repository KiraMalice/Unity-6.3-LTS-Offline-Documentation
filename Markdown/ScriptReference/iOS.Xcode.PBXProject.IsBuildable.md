---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.IsBuildable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.IsBuildable.html"
source_sha256: ab6c3f2be31b14b2052668cd9ccbfa035af6c2f476073a0f2dc36a51d103467a
---

# [PBXProject](iOS.Xcode.PBXProject.md).IsBuildable

## Declaration

```csharp
public static bool IsBuildable(string ext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ext | The file extension. **Note**: A leading `.` is not necessary but is accepted. |

### Returns

**bool**
Returns true if the file can be built.

### Description

Checks if a file with the given extension can be built by Xcode.

**Note**: Returns true if the extension is not known by PBXProject.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_IsBuildable  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {
        // Specify file extension you want to check
        string extension = "txt";

        // Check if the file extension can be built by Xcode
        bool isBuildable = PBXProject.IsBuildable(extension);
        Debug.Log("Extension " + extension + " " + (isBuildable ? "is" : "is not") + " buildable by Xcode");
    }
}
```
