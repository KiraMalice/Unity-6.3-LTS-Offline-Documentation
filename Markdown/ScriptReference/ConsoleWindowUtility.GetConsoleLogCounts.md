---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConsoleWindowUtility.GetConsoleLogCounts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConsoleWindowUtility.GetConsoleLogCounts.html"
source_sha256: c45c328e6855b1edda7242404e6e85d569bc5f9dae7e6b20af2d779e5ae63df5
---

# [ConsoleWindowUtility](ConsoleWindowUtility.md).GetConsoleLogCounts(out int, out int, out int)

## Declaration

```csharp

```

### Description

Retrieve the current counts of messages in the Console Window.

Returns the current number of Error, Warning, and Log messages that are currently present in the Console Window.

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    [MenuItem("Example/Print Log Counts")]
    static void PrintLogCounts()
    {
        ConsoleWindowUtility.GetConsoleLogCounts(out int error, out int warning, out int log);
        Debug.Log($"Errors: {error}, Warnings: {warning}, Info: {log}");
    }
}
```
