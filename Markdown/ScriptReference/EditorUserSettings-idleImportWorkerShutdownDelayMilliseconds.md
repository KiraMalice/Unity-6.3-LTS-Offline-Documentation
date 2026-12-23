---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserSettings-idleImportWorkerShutdownDelayMilliseconds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserSettings-idleImportWorkerShutdownDelayMilliseconds.html"
source_sha256: 8e59b19d24b05d45cb7cf56b19622a3e788fa1fa85141b8a47f3f03655a980c2
---

# [EditorUserSettings](EditorUserSettings.md).idleImportWorkerShutdownDelayMilliseconds

## Declaration

```csharp
public static int idleImportWorkerShutdownDelayMilliseconds;
```

### Description

Time in milliseconds that the Editor waits before shutting down idle import workers.

The Editor shuts down any import workers that are idle for any time longer than the specified delay.
