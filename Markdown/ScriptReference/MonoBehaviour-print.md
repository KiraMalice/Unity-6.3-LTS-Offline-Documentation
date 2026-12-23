---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour-print.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour-print.html"
source_sha256: 710eaf567f74c41fc70dba107c6e034d4dbf2f20d3fce7e4131edee1f0ee26bb
---

# [MonoBehaviour](MonoBehaviour.md).print

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public static void print(object message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| message | The message to display in the console. |

### Description

Logs a message to the Unity Console. Functionally equivalent to Debug.Log.

The `print` method is a functionally equivalent alternative to [Debug.Log](Debug.Log.md) when used in a Monobehaviour script. Refer to [Debug.Log](Debug.Log.md) for more information.  
  
Additional resources: [Debug.Log](Debug.Log.md), [Debug.LogWarning](Debug.LogWarning.md), [Debug.LogError](Debug.LogError.md).

```csharp
using UnityEngine;

public class PrintExample : MonoBehaviour
{
    public int playerHealth = 85;
    public int maxHealth = 100;

    void Start()
    {
        // Simply print a message in the console
        print("The Start method has been called.");

        // Log variables using string interpolation
        print($"Initial player health: {playerHealth}");

        // Log a variable using formatting
        float healthPercentage = playerHealth / (float)maxHealth;
        print($"The player's total score is: {healthPercentage:F2}");
    }
}
```
