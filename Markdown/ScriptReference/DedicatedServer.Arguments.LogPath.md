---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DedicatedServer.Arguments.LogPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DedicatedServer.Arguments.LogPath.html"
source_sha256: 476dd96cf6306fd81f87afe2930d9767417e8941159678ec6de7206416e54363
---

# [Arguments](DedicatedServer.Arguments.md).LogPath

## Declaration

```csharp
public static string LogPath;
```

### Description

The directory path where the dedicated server writes log files.

The log directory that Unity parses from the `-logpath` command-line flag. If the flag isn't present, Unity uses the value from Dedicated Server Player settings. If no value is configured, this property returns `null`.
When you pass `-logfile` instead of `-logpath`, the getter returns the directory portion of the log file path.
