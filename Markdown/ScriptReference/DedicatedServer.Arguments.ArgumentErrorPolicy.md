---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DedicatedServer.Arguments.ArgumentErrorPolicy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DedicatedServer.Arguments.ArgumentErrorPolicy.html"
source_sha256: 20d0711be01126a745b1d3238614a4a5ef6ff0a2658e280d9d6977901dde5878
---

# ArgumentErrorPolicy

enumeration

## Declaration

```csharp

```

### Description

Specifies how Unity handles errors in dedicated server command line arguments.

Use this enum with [Arguments.ErrorPolicy](DedicatedServer.Arguments.ErrorPolicy.md) to control whether Unity ignores, warns, or stops the server when it encounters unknown arguments or invalid argument values.

### Properties

| Property | Description |
| --- | --- |
| [Ignore](DedicatedServer.Arguments.ArgumentErrorPolicy.Ignore.md) | Ignore argument errors |
| [Warn](DedicatedServer.Arguments.ArgumentErrorPolicy.Warn.md) | Warn about argument errors |
| [Fatal](DedicatedServer.Arguments.ArgumentErrorPolicy.Fatal.md) | Terminate the server when an argument error occurs. |
