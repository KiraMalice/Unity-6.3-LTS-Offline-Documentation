---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.IsKnownExtension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.IsKnownExtension.html"
source_sha256: d5bc7a413e4c7d1652ce020e9803752886fdb0146f43bf2333f82333c888c53e
---

# [PBXProject](iOS.Xcode.PBXProject.md).IsKnownExtension

## Declaration

```csharp
public static bool IsKnownExtension(string ext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ext | The file extension. The leading `.` is not necessary but is accepted. |

### Returns

**bool**
Returns true of the extension is known.

### Description

Checks if files with the given extension are known to PBXProject.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_IsKnownExtension  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {
        // Specify file extension you want to check
        string extension = "txt";

        // Check if the file extension is known to PBXProject
        bool isKnown = PBXProject.IsKnownExtension(extension);
        Debug.Log("Extension " + extension + " " + (isKnown ? "is" : "is not") + " known to PBXProject");
    }
}
```
