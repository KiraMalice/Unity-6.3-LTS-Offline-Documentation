---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-levelCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-levelCount.html"
source_sha256: 13788da53c608de030d592022d33ea0911dae5b4cbec582dcfc1df86dee28849
---

**Method group is Obsolete**

# [Application](Application.md).levelCount

## Declaration

```csharp
Obsolete 

public static int levelCount;
```

### Description

The total number of levels available (Read Only).

```csharp
using UnityEngine;

class Example : MonoBehaviour
{
    void Start()
    {
        //Loads a random level
        Application.LoadLevel(Random.Range(0, Application.levelCount - 1));
    }
}
```
