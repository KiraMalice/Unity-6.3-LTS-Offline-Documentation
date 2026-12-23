---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.RetrieveStartupLogs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.RetrieveStartupLogs.html"
source_sha256: 00051379952efc13256930b79fcec77275d7154bf4d33b3e126b914a98fba343
---

# [Debug](Debug.md).RetrieveStartupLogs

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static StartupLog[] RetrieveStartupLogs();
```

### Description

Returns any captured startup logs

If startup logs are being captured, all captured logs will be returned. Capturing will also be disabled.
