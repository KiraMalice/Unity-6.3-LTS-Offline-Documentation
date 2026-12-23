---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevel.PlayerLoop.GetDefaultPlayerLoop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevel.PlayerLoop.GetDefaultPlayerLoop.html"
source_sha256: fbf66222cc4f536b47021df0c6efb1dfe3e2e23487965707713f17ec8580c7da
---

# [PlayerLoop](LowLevel.PlayerLoop.md).GetDefaultPlayerLoop

## Declaration

```csharp
public static LowLevel.PlayerLoopSystem GetDefaultPlayerLoop();
```

### Description

Returns a Player loop system representing the default update order of all engine systems in Unity.

The default update order is the order in which systems update unless you change it with [SetPlayerLoop](LowLevel.PlayerLoop.SetPlayerLoop.md). The [PlayerLoopSystem](LowLevel.PlayerLoopSystem.md) returned by this method can be modified to create a custom update order which you can set using [SetPlayerLoop](LowLevel.PlayerLoop.SetPlayerLoop.md). If a custom Player loop has been previously set, then use [GetCurrentPlayerLoop](LowLevel.PlayerLoop.GetCurrentPlayerLoop.md) to retrieve and further modify the current update order.

```csharp
using System.Text;
using UnityEngine.LowLevel;
using UnityEngine;

public static class PrintDefaultPlayerLoop
{
    //Retrieve the default Player loop system and iterate over its subsystems to print them.

    //Run this method on runtime initialization
    [RuntimeInitializeOnLoadMethod]
    private static void AppStart()
    {
        StringBuilder sb = new();
        // Pass the default Player loop to the recursive print function
        RecursivePlayerLoopPrint(PlayerLoop.GetDefaultPlayerLoop(), sb, 0);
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
