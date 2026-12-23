---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-unityVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-unityVersion.html"
source_sha256: a60b62e0c14b4d41b5bf6ba9886f4b9a82b5b91c80c9a5f2071c82436fb4b352
---

# [Application](Application.md).unityVersion

## Declaration

```csharp
public static string unityVersion;
```

### Description

The version of the Unity runtime used to play the content.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        print("Version of the runtime: " + Application.unityVersion);
    }
}
```
