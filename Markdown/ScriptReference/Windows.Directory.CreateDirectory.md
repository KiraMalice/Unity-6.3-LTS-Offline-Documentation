---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Directory.CreateDirectory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Directory.CreateDirectory.html"
source_sha256: 5c81e20672a92adeda519aaca43146d2e03e6d2e0f678fcd36ac4e77fae8aaf8
---

# [Directory](Windows.Directory.md).CreateDirectory

## Declaration

```csharp
public static void CreateDirectory(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The directory path to create. |

### Description

Creates directory in the specified path.

This method has no return value and doesn't report whether it successfully created the directory. It doesn't throw an exception if the directory already exists or if creation fails.  
  
**Note:** This method is available only on the Universal Windows Platform.
