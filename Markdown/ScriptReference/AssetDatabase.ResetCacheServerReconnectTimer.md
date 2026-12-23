---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ResetCacheServerReconnectTimer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ResetCacheServerReconnectTimer.html"
source_sha256: 8db2c6945baf50d15c1f5158462861c9080448b5440e35475a8ea79db5b9e6b0
---

# [AssetDatabase](AssetDatabase.md).ResetCacheServerReconnectTimer

## Declaration

```csharp
public static void ResetCacheServerReconnectTimer();
```

### Description

Resets the internal cache server connection reconnect timer values. The default delay timer value is 1 second, and the max delay value is 5 minutes. Everytime a connection attempt fails it will double the delay timer value, until a maximum time of the max value.
