---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer-timestamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer-timestamp.html"
source_sha256: 4415d44049c7d56e6929204b529c4deb28dc4197aab7ddfeb22887edecbb477a
---

# [SearchIndexer](Search.SearchIndexer.md).timestamp

## Declaration

```csharp
public long timestamp;
```

### Description

Indicates when the search index was last modified.

In example, this timestamp is used with the [SearchMonitor.GetDiff](Search.SearchMonitor.GetDiff.md) function to gather all the changes that happened since the last time this index was modified.
