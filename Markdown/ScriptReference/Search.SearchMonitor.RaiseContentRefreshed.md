---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchMonitor.RaiseContentRefreshed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchMonitor.RaiseContentRefreshed.html"
source_sha256: dc620003eec5d13a86e1bff9d575f890b56f879f6a90f005186e3d4c2aad45d4
---

# [SearchMonitor](Search.SearchMonitor.md).RaiseContentRefreshed

## Declaration

```csharp
public static void RaiseContentRefreshed(string[] updated,
string[] removed,
string[] moved);
```

### Parameters

| Parameter | Description |
| --- | --- |
| updated | Assets that were updated. |
| removed | Assets that were removed. |
| moved | Assets that were moved. |

### Description

Mark content to be refreshed.
