---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TestTools.Coverage.ResetAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TestTools.Coverage.ResetAll.html"
source_sha256: a2c3ea15c6e15483b7408b2d6c2430113ea4e6748c47d87f125a157e46a0dc6b
---

# [Coverage](TestTools.Coverage.md).ResetAll

## Declaration

```csharp
public static void ResetAll();
```

### Description

Resets all coverage data.

```csharp
using UnityEngine;
using UnityEngine.TestTools;

public class CoverageExample : MonoBehaviour
{
    void Start()
    {
        // Reset all coverage data that has been captured up to this point.
        Coverage.ResetAll();
    }
}
```
