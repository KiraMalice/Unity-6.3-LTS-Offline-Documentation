---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevel.PlayerLoop.GetCurrentPlayerLoop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevel.PlayerLoop.GetCurrentPlayerLoop.html"
source_sha256: 8fed6aeecda09007ff2025db684f01b4a5292c072777230af34c07bba3b13163
---

# [PlayerLoop](LowLevel.PlayerLoop.md).GetCurrentPlayerLoop

## Declaration

```csharp
public static LowLevel.PlayerLoopSystem GetCurrentPlayerLoop();
```

### Description

Returns a Player loop system representing the current update order of all engine systems in Unity.

The [PlayerLoopSystem](LowLevel.PlayerLoopSystem.md) returned by this method can be modified to create a custom update order which you can set using [SetPlayerLoop](LowLevel.PlayerLoop.SetPlayerLoop.md). If no custom loop has been set with [SetPlayerLoop](LowLevel.PlayerLoop.SetPlayerLoop.md), then `GetCurrentPlayerLoop` returns the same result as [GetDefaultPlayerLoop](LowLevel.PlayerLoop.GetDefaultPlayerLoop.md).  
  
 Additional resources: [PlayerLoopSystem](LowLevel.PlayerLoopSystem.md)

```csharp
using System.Text;
using UnityEngine.LowLevel;
using UnityEngine;

public static class PrintCurrentPlayerLoop
{
    //Retrieve the current Player loop system and iterate over its subsystems to print them.

    //Run this method on runtime initialization
    [RuntimeInitializeOnLoadMethod]
    private static void AppStart()
    {
        StringBuilder sb = new();
        // Pass the current Player loop to the recursive print function
        RecursivePlayerLoopPrint(PlayerLoop.GetCurrentPlayerLoop(), sb, 0);
        Debug.Log(sb.ToString());
    }
    // Loop through the Player loop tree structure and add the names of the systems to the StringBuilder
    private static void RecursivePlayerLoopPrint(PlayerLoopSystem playerLoopSystem, StringBuilder sb, int depth)
    {
        if (depth == 0)
        {
            sb.AppendLine("ROOT NODE");
        }
        else if (playerLoopSystem.type != null)
        {
            for (int i = 0; i < depth; i++)
            {
                sb.Append("\t");
            }
            sb.AppendLine(playerLoopSystem.type.Name);
        }
        if (playerLoopSystem.subSystemList != null)
        {
            depth++;
            foreach (var s in playerLoopSystem.subSystemList)
            {
                RecursivePlayerLoopPrint(s, sb, depth);
            }
            depth--;
        }
    }
}
```
