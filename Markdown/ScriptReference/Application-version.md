---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-version.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-version.html"
source_sha256: 88c17ff46a5b2f1f35c0afa4a3562db0a360a8d421d26c7d0bd6db290c8e246c
---

# [Application](Application.md).version

## Declaration

```csharp
public static string version;
```

### Description

Returns application version number (Read Only).

This function returns the current version of the application. This is read-only. To set the version number in Unity, go to **Edit**>**Project Settings**>**Player**.  
  
Unity uses [PlayerSettings.bundleVersion](PlayerSettings-bundleVersion.md) on all platforms, so `Application.version` returns that same version string at runtime.

```csharp
using UnityEngine;

public class ApplicationVersionExample : MonoBehaviour
{
    void Start()
    {
        // This prints the value set in Edit>Project Settings>Player>Version (default 0.1).
        Debug.Log("Application Version : " + Application.version);
    }
}
```
