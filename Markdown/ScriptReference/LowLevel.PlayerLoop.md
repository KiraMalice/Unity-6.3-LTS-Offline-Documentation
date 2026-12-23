---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevel.PlayerLoop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevel.PlayerLoop.html"
source_sha256: c6d01fdf2fd1ea80e0ed9d3d6c8b07ad4d18181dc8ddefc2f124cba795ec77f3
---

# PlayerLoop

class in
UnityEngine.LowLevel

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides static methods for retrieving and modifying the Unity Player loop.

The Player loop is the full set of updates for different core systems that run on every iteration of a Unity runtime application's main execution loop. The `PlayerLoop` class can't be instantiated but is a utility class that provides static methods for retrieving and modifying the Player loop, which is represented as a [PlayerLoopSystem](LowLevel.PlayerLoopSystem.md).  
  
Use a combination of these methods to customize the Player loop. You can use [PlayerLoop.GetDefaultPlayerLoop](LowLevel.PlayerLoop.GetDefaultPlayerLoop.md) to retrieve the default Player loop as a `PlayerLoopSystem`, under which other instances of `PlayerLoopSystem` are nested as the [PlayerLoopSystem.subSystemList](LowLevel.PlayerLoopSystem-subSystemList.md). You can modify this `PlayerLoopSystem` or create your own and supply it as the parameter to [PlayerLoop.SetPlayerLoop](LowLevel.PlayerLoop.SetPlayerLoop.md) to replace the default Player loop with a custom one. You can then use [PlayerLoop.GetCurrentPlayerLoop](LowLevel.PlayerLoop.GetCurrentPlayerLoop.md) to retrieve and make additional modifications to the current Player loop.  
  
Additional resources: [PlayerLoopSystem](LowLevel.PlayerLoopSystem.md).

```csharp
using System.Collections.Generic;
using UnityEngine.LowLevel;
using UnityEngine.PlayerLoop;
using UnityEngine;
using System.Text;

// Insert a custom update at a specified point (after an existing update phase) in the Player Loop and print the result.

public class MyCustomUpdate { } // Empty class to use as a type identifier for the custom update

public static class CustomLoop
{
    //Run this method on runtime initialization
    [RuntimeInitializeOnLoadMethod]
    private static void AppStart()
    {
        // Retrieve the current Player loop system, which reflects any prior modifications.
        var currentLoop = PlayerLoop.GetCurrentPlayerLoop();

        // Create a custom update system
        var myCustomUpdate = new PlayerLoopSystem
        {
            subSystemList = null,
            updateDelegate = CustomUpdate,
            type = typeof(MyCustomUpdate)
        };
        
        // Add the custom update system after the PreLateUpdate phase in the Player Loop
        var loopWithCustomUpdate = InsertSystemAfter<PreLateUpdate>(in currentLoop, myCustomUpdate);
        PlayerLoop.SetPlayerLoop(loopWithCustomUpdate);

        // Print the current Player loop to verify the custom update was added
        StringBuilder sb = new();
        RecursivePlayerLoopPrint(PlayerLoop.GetCurrentPlayerLoop(), sb, 0);
        Debug.Log(sb.ToString());
    }

    private static PlayerLoopSystem InsertSystemAfter<T>(in PlayerLoopSystem loopSystem, PlayerLoopSystem newSystem) where T : struct
    {
        // Create a new root PlayerLoopSystem
        PlayerLoopSystem newPlayerLoop = new()
        {
            loopConditionFunction = loopSystem.loopConditionFunction,
            type = loopSystem.type,
            updateDelegate = loopSystem.updateDelegate,
            updateFunction = loopSystem.updateFunction
        };
        // Create a new list to populate with subsystems, including the custom system
        List<PlayerLoopSystem> newSubSystemList = new();

        //Iterate through the subsystems in the existing loop we passed in and add them to the new list
        if (loopSystem.subSystemList != null)
        {
            for (var i = 0; i < loopSystem.subSystemList.Length; i++)
            {
                newSubSystemList.Add(loopSystem.subSystemList[i]);
                // If the previously added subsystem is of the type to add after, add the custom system
                if (loopSystem.subSystemList[i].type == typeof(T))
                {
                    newSubSystemList.Add(newSystem);
                }
            }
        }

        newPlayerLoop.subSystemList = newSubSystemList.ToArray();
        return newPlayerLoop;
    }

    //Custom update function that will be called in the Player Loop
    private static void CustomUpdate()
    {
        Debug.Log("Custom update running!");
    }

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

### Static Methods

| Method | Description |
| --- | --- |
| [GetCurrentPlayerLoop](LowLevel.PlayerLoop.GetCurrentPlayerLoop.md) | Returns a Player loop system representing the current update order of all engine systems in Unity. |
| [GetDefaultPlayerLoop](LowLevel.PlayerLoop.GetDefaultPlayerLoop.md) | Returns a Player loop system representing the default update order of all engine systems in Unity. |
| [SetPlayerLoop](LowLevel.PlayerLoop.SetPlayerLoop.md) | Set a new custom update order for all engine systems in Unity. |
