---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DedicatedServer.Arguments.LogLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DedicatedServer.Arguments.LogLevel.html"
source_sha256: 7cc589a9a988f633bab6ca9c01dac0660fdff6d492fd37f710b884164e1aef8e
---

# [Arguments](DedicatedServer.Arguments.md).LogLevel

## Declaration

```csharp
public static Nullable<int> LogLevel;
```

### Description

The minimum log level the server uses for console and file output.

The log level that Unity parses from the `-loglevel` command-line flag. If the flag isn't present, Unity uses the value from Dedicated Server Player settings. If no value is configured, this property returns `null`.
The log level is an integer value where `0` is debug and `1` is info.
