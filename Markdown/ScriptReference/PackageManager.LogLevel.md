---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.LogLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.LogLevel.html"
source_sha256: b38dcc670e4b84568f59b0ac3d45936664c852196f19a5da7414a3a94d32c75e
---

# LogLevel

enumeration

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Options for different levels of log information supported by the Package Manager.

Set the Package Manager log level to get an appropriate level of detail in the log file. You can temporarily set a lower level, which generates more log information. This technique can help you understand the Package Manager's operations if something unexpected happens. When you complete your investigation, the recommended best practice is to raise the log level to prevent bloating the Package Manager log file.

```csharp
using System;
using UnityEditor.PackageManager;
using UnityEngine;

[ExecuteInEditMode]
public class PackageLogExample: MonoBehaviour
{
    void Start()
    {
        Debug.Log($"Current log level: {Client.LogLevel}");
       
        // Set to Debug to see extra debug level operation logs
        Client.LogLevel = LogLevel.Debug;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.LogLevel.Error.md) | Only unexpected errors and failures are logged. |
| [Warn](PackageManager.LogLevel.Warn.md) | Abnormal situations that may result in problems are reported, in addition to anything from the LogLevel.Error level. |
| [Info](PackageManager.LogLevel.Info.md) | High-level informational messages are reported, in addition to anything from the LogLevel.Warn level. |
| [Verbose](PackageManager.LogLevel.Verbose.md) | Detailed informational messages are reported, in addition to anything from the LogLevel.Info level. |
| [Debug](PackageManager.LogLevel.Debug.md) | Debugging messages are reported, in addition to anything from the LogLevel.Verbose level. |
| [Silly](PackageManager.LogLevel.Silly.md) | Extremely detailed messages are reported, in addition to anything from the LogLevel.Debug level. |
