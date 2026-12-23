---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-frameCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-frameCount.html"
source_sha256: 5febdd725827e4e7a1c40365f67d7a88a3bab4a505cf607eaa1367fa6b7884d7
---

# [Time](Time.md).frameCount

## Declaration

```csharp
public static int frameCount;
```

### Description

The total number of frames since the start of the game (Read Only).

This value starts at 0 and increases by 1 on each [Update](PlayerLoop.Update.md) phase.  
  
Internally, Unity uses a 64 bit integer which it downcasts to 32 bits when this is called, and discards the most significant (i.e. top) 32 bits.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Ensures RecalculateValue only performs
    // its operations once per frame.
    static private int lastRecalculation = -1;

    static void RecalculateValue()
    {
        if (lastRecalculation == Time.frameCount)
            return;

        // Mark that we've processed for this frame
        lastRecalculation = Time.frameCount;

        // Process data only once per frame
        // ProcessData.AndDoSomeCalculations();
    }
}
```

**Note:** frameCount starts once all Awake functions have finished. The frameCount value is undefined during Awake functions.
