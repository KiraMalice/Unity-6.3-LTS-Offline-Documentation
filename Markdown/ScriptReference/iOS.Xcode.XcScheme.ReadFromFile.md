---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.XcScheme.ReadFromFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.XcScheme.ReadFromFile.html"
source_sha256: 983a93644229d53f0f7b1b91caad68bf5ae3865e6daaccab64926bcb1339829e
---

# [XcScheme](iOS.Xcode.XcScheme.md).ReadFromFile

## Declaration

```csharp
public void ReadFromFile(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path of the file. |

### Description

Reads the scheme from a file identified by the given path.

The existing values of this XcScheme instance are discarded and replaced with the values read from the file.  
  
Get the path to the Unity project build folder containing your Xcode project using a post-process build callback function. XcScheme files are stored within the Xcode project package under the `xcshareddata` folder.
Additional resources: [PostProcessBuildAttribute](Callbacks.PostProcessBuildAttribute.md).
