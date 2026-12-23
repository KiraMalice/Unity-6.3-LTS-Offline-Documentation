---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TestTools.Coverage-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TestTools.Coverage-enabled.html"
source_sha256: c0cd0164efa9e2fff8d610a12606cc0f4a8a56a5aff96b181b7747737d20731b
---

# [Coverage](TestTools.Coverage.md).enabled

## Declaration

```csharp
public static bool enabled;
```

### Returns

**bool**
Returns true if code coverage is enabled; otherwise, returns false.

### Description

Enables or disables code coverage. Note that Code Coverage can affect the performance.

```csharp
// Create a new C# script called CodeCoverageMenuItem and place it under the Editor folder.

// This class creates a toggle menu item under Code Coverage > Enable Code Coverage.
// Use it to enable/disable Code Coverage.

using UnityEditor;
using UnityEngine.TestTools;

class CodeCoverageMenuItem
{
    const string EnableCodeCoverageItemName = "Code Coverage/Enable Code Coverage";

    [MenuItem(EnableCodeCoverageItemName, false)]
    static void EnableCodeCoverage()
    {
        Coverage.enabled = !Coverage.enabled;
    }

    [MenuItem(EnableCodeCoverageItemName, true)]
    static bool EnableCodeCoverageValidate()
    {
        Menu.SetChecked(EnableCodeCoverageItemName, Coverage.enabled);
        return true;
    }
}
```
