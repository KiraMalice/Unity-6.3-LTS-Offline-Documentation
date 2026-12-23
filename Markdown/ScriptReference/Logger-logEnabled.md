---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger-logEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger-logEnabled.html"
source_sha256: 4c2a42b869373c2cf1611f1a028aed78102ae60f13f69991a8b65789c630118d
---

# [Logger](Logger.md).logEnabled

## Declaration

```csharp
public bool logEnabled;
```

### Description

To runtime toggle debug logging [ON/OFF].

```csharp
using UnityEngine;
using System.Collections;

public class MyGameClass : MonoBehaviour
{
    private static ILogger logger = Debug.unityLogger;
    private static string kTAG = "MyGameTag";

    void Start()
    {
        logger.logEnabled = Debug.isDebugBuild;

        logger.Log(kTAG, "This log will be displayed only in debug build");
    }
}
```
