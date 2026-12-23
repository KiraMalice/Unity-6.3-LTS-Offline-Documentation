---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DedicatedServer.Arguments.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DedicatedServer.Arguments.html"
source_sha256: 8d52603cf099a8138cbfca961c2dca0f3a1067cc64964800e95d693c84852e56
---

# Arguments

class in
UnityEngine.DedicatedServer

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

DedicatedServer.Arguments provide accessors for common CLI options.

Use the `Arguments` class to read or override dedicated server settings that Unity parses from the process command line at startup. Each property maps to a command-line flag.
When you launch a server without a command-line flag, Unity uses the value from Dedicated Server Player settings. If a value isn't set on the command line or in Player settings, the corresponding property returns `null`.  
  
 To list supported command-line flags, launch the server with `-help`.

### Static Properties

| Property | Description |
| --- | --- |
| [ErrorPolicy](DedicatedServer.Arguments.ErrorPolicy.md) | The policy Unity uses when dedicated server command-line arguments are invalid. |
| [LogLevel](DedicatedServer.Arguments.LogLevel.md) | The minimum log level the server uses for console and file output. |
| [LogPath](DedicatedServer.Arguments.LogPath.md) | The directory path where the dedicated server writes log files. |
| [Port](DedicatedServer.Arguments.Port.md) | The port on which the server listens for connections. |
| [QueryPort](DedicatedServer.Arguments.QueryPort.md) | The port on which the server listens for status query requests. |
| [QueryType](DedicatedServer.Arguments.QueryType.md) | The query protocol the dedicated server uses to handle status requests. |
| [TargetFramerate](DedicatedServer.Arguments.TargetFramerate.md) | The target frame rate for the dedicated server process. This is the rate at which the server processes frames. |
