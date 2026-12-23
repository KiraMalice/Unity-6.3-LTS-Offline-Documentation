---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchMonitor.GetDiff.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchMonitor.GetDiff.html"
source_sha256: 64068f08eb381cc670684285f782630d10ac380c550cc8916aeda6e6f95fae2d
---

# [SearchMonitor](Search.SearchMonitor.md).GetDiff

## Declaration

```csharp
public static Search.AssetIndexChangeSet GetDiff(long timestamp,
IEnumerable<string> deletedAssets,
Func<string,bool> predicate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timestamp | Timestamp to be compared. |
| deletedAssets | Any untracked deleted assets. |
| predicate | Predicate used to filter the asset changeset. |

### Returns

**AssetIndexChangeSet**
Changeset.

### Description

Returns the assets that changed since a point in time.
