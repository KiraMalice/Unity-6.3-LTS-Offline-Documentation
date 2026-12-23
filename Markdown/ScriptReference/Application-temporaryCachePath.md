---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-temporaryCachePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-temporaryCachePath.html"
source_sha256: 2d69eaf37ed753b39963b6e5409f86b1bfbccbf038e4f563707970a35ea6e984
---

# [Application](Application.md).temporaryCachePath

## Declaration

```csharp
public static string temporaryCachePath;
```

### Description

Contains the path to a temporary data / cache directory (Read Only).

This path is unique per Unity project, but it isn't unique for multiple concurrent instances of the same project.  
  
 To obtain unique temporary paths, use [FileUtil.GetUniqueTempPathInProject](FileUtil.GetUniqueTempPathInProject.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // print the path to the temporary data folder
        print(Application.temporaryCachePath);
    }
}
```
