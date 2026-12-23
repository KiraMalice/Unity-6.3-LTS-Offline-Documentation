---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.PeriodicBadgeUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.PeriodicBadgeUpdate.html"
source_sha256: cd28ecf40e680560ddaf6eb06cfac56db476378b53d1af4c06c9a80100206c70
---

# [Tile](WSA.Tile.md).PeriodicBadgeUpdate

## Declaration

```csharp
public void PeriodicBadgeUpdate(string uri,
float interval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | A remote location from where to retrieve tile update |
| interval | A time interval in minutes, will be rounded to a value, supported by the system |

### Description

Starts periodic update of a badge on a tile.

A remote uri will be checked periodically to retrieve an update for a badge.
