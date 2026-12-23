---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.PeriodicUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.PeriodicUpdate.html"
source_sha256: 040a57db9930c572f87594a2ab619716b5af8b7d55db33c9c8fb5fc7c675759d
---

# [Tile](WSA.Tile.md).PeriodicUpdate

## Declaration

```csharp
public void PeriodicUpdate(string uri,
float interval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | a remote location fromwhere to retrieve tile update |
| interval | a time interval in minutes, will be rounded to a value, supported by the system |

### Description

Starts periodic update of a tile.

A remote uri will be checked periodically to retrieve an update for a tile.
