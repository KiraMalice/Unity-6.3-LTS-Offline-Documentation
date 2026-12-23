---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.XcScheme.WriteToFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.XcScheme.WriteToFile.html"
source_sha256: b148547c94d9402dbcfe6af395a45c0a500ef48fb5c86c039d606c4978e80aa8
---

# [XcScheme](iOS.Xcode.XcScheme.md).WriteToFile

## Declaration

```csharp
public void WriteToFile(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to write the project contents to. |

### Description

Writes the scheme contents to the specified file.

Set the path to the Unity project build folder containing your Xcode project using a post-process build callback function. XcScheme files are stored within the Xcode project package under the `xcshareddata` folder.  
  
Additional resources: [PostProcessBuildAttribute](Callbacks.PostProcessBuildAttribute.md).
